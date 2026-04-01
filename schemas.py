from pydantic import BaseModel, Field
from typing import Optional

class VMCreate(BaseModel):
    """
    Schéma Pydantic définissant le payload pour la création d'une machine virtuelle.
    """
    vmid: int = Field(..., description="L'ID entier de la nouvelle VM à créer")
    name: str = Field(..., description="Le nom de la nouvelle VM")
    template_vmid: Optional[int] = Field(None, description="L'ID entier du template Proxmox à cloner (Optionnel)")
    memory: Optional[int] = Field(2048, description="Mémoire RAM de la VM en Mo")
    cores: Optional[int] = Field(2, description="Nombre de coeurs CPU alloués")
    net0: Optional[str] = Field("virtio,bridge=vmbr0", description="Configuration de l'interface réseau")
