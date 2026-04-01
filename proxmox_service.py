import urllib3
from proxmoxer import ProxmoxAPI
from config import settings

class ProxmoxService:
    """
    Service contenant l'ensemble de la logique métier pour interagir avec Proxmox.
    Utilise la bibliothèque proxmoxer.
    """
    
    def __init__(self):
        # Désactivation de la vérification SSL si spécifié dans la config (uniquement pour dév/test)
        if not settings.PROXMOX_VERIFY_SSL:
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
            
        # Initialisation du client API Proxmox avec authentification par Token
        self.proxmox = ProxmoxAPI(
            settings.PROXMOX_HOST,
            user=settings.PROXMOX_USER,
            token_name=settings.PROXMOX_TOKEN_ID,
            token_value=settings.PROXMOX_TOKEN_SECRET,
            verify_ssl=settings.PROXMOX_VERIFY_SSL
        )
        self.node = settings.PROXMOX_NODE

    def create_vm(self, new_vmid: int, name: str, memory: int, cores: int, net0: str, template_vmid: int = None):
        """
        Crée une VM (par clonage ou de zéro), la configure, puis la démarre.
        """
        if template_vmid:
            # 1. Cloner le template
            self.proxmox.nodes(self.node).qemu(template_vmid).clone.post(
                newid=new_vmid, 
                name=name, 
                full=1  # full clone
            )
            
            # 2. Configurer la VM (RAM, CPU, Réseau)
            self.proxmox.nodes(self.node).qemu(new_vmid).config.post(
                memory=memory,
                cores=cores,
                net0=net0
            )
            msg = f"VM '{name}' (ID: {new_vmid}) clonée, configurée et démarrée."
        else:
            # Création à partir de zéro
            self.proxmox.nodes(self.node).qemu.post(
                vmid=new_vmid,
                name=name,
                memory=memory,
                cores=cores,
                net0=net0,
                ostype="l26" # Système d'exploitation type Linux par défaut
            )
            msg = f"VM '{name}' (ID: {new_vmid}) créée de zéro, configurée et démarrée."
        
        # 3. Démarrer automatiquement la VM fraîchement configurée
        self.start_vm(new_vmid)
        
        return {
            "status": "success", 
            "message": msg
        }

    def start_vm(self, vmid: int):
        """Démarre une VM."""
        self.proxmox.nodes(self.node).qemu(vmid).status.start.post()
        return {"status": "success", "message": f"VM {vmid} démarrée avec succès."}

    def stop_vm(self, vmid: int):
        """Arrête brutalement (stop) une VM. 
        Note : pour un arrêt propre (graceful), il faudrait utiliser .status.shutdown.post()"""
        self.proxmox.nodes(self.node).qemu(vmid).status.stop.post()
        return {"status": "success", "message": f"VM {vmid} arrêtée avec succès."}

    def pause_vm(self, vmid: int):
        """Mise en pause (suspend) de la VM."""
        self.proxmox.nodes(self.node).qemu(vmid).status.suspend.post()
        return {"status": "success", "message": f"VM {vmid} mise en pause."}

    def get_all_vms(self):
        """Récupère la liste de toutes les VMs (QEMU)."""
        vms = self.proxmox.nodes(self.node).qemu.get()
        return {
            "status": "success",
            "count": len(vms),
            "vms": vms
        }

    def get_vm_status(self, vmid: int):
        """Récupère le statut détaillé d'une VM spécifique. (Bonus)"""
        status_info = self.proxmox.nodes(self.node).qemu(vmid).status.current.get()
        return {
            "status": "success",
            "data": status_info
        }
