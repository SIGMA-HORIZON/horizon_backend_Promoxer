from fastapi import FastAPI, HTTPException, Depends
from schemas import VMCreate
from proxmox_service import ProxmoxService

app = FastAPI(
    title="Proxmox VM Manager API", 
    description="API REST permettant la gestion de machines virtuelles sur Proxmox VE.",
    version="1.0.0"
)

# Fonction de dépendance FastAPI pour injecter ProxmoxService dans les requêtes
def get_proxmox_service():
    try:
        service = ProxmoxService()
        return service
    except Exception as e:
        # Erreur lors de l'initialisation du service (ex: problème de configuration)
        raise HTTPException(status_code=500, detail=f"Erreur d'initialisation du service Proxmox: {str(e)}")


@app.post("/vm/create", summary="Créer et démarrer une VM", tags=["Virtual Machines"])
def endpoint_create_vm(vm_data: VMCreate, service: ProxmoxService = Depends(get_proxmox_service)):
    """
    Crée une VM en clonant un template existant. 
    Configure la RAM, le CPU et le réseau, puis la démarre automatiquement.
    """
    try:
        return service.create_vm(
            new_vmid=vm_data.vmid,
            name=vm_data.name,
            memory=vm_data.memory,
            cores=vm_data.cores,
            net0=vm_data.net0,
            template_vmid=vm_data.template_vmid
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/vm/{vmid}/start", summary="Démarrer une VM existante", tags=["Virtual Machines"])
def endpoint_start_vm(vmid: int, service: ProxmoxService = Depends(get_proxmox_service)):
    """
    Démarre une VM à l'aide de son identifiant (VMID).
    """
    try:
        return service.start_vm(vmid)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/vm/{vmid}/stop", summary="Arrêter une VM", tags=["Virtual Machines"])
def endpoint_stop_vm(vmid: int, service: ProxmoxService = Depends(get_proxmox_service)):
    """
    Arrête une VM instantanément à l'aide de son identifiant (VMID).
    """
    try:
        return service.stop_vm(vmid)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/vm/{vmid}/pause", summary="Mettre une VM en pause", tags=["Virtual Machines"])
def endpoint_pause_vm(vmid: int, service: ProxmoxService = Depends(get_proxmox_service)):
    """
    Met en état suspendu (pause) une VM existante.
    """
    try:
        return service.pause_vm(vmid)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/vm", summary="Lister toutes les VM", tags=["Virtual Machines"])
def endpoint_list_vms(service: ProxmoxService = Depends(get_proxmox_service)):
    """
    Récupère la liste de l'ensemble des VMs qemu du noeud Proxmox.
    """
    try:
        return service.get_all_vms()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/vm/{vmid}/status", summary="Obtenir le statut d'une VM", tags=["Information (Bonus)"])
def endpoint_get_vm_status(vmid: int, service: ProxmoxService = Depends(get_proxmox_service)):
    """
    (Bonus) Récupère les métadonnées et le statut en cours (running, stopped, etc.) d'une VM donnée.
    """
    try:
        return service.get_vm_status(vmid)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
