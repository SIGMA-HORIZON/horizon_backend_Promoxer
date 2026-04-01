from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Configuration de l'application. 
    Les variables sont chargées automatiquement depuis le fichier .env (s'il existe) 
    ou depuis les variables d'environnement du système.
    """
    PROXMOX_HOST: str
    PROXMOX_NODE: str
    PROXMOX_USER: str
    PROXMOX_TOKEN_ID: str
    PROXMOX_TOKEN_SECRET: str
    PROXMOX_VERIFY_SSL: bool = False

    class Config:
        env_file = ".env"

# Instance unique de configuration utilisée partout dans l'application
settings = Settings()
