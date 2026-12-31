import subprocess
from typing import Optional

from netpulse.models import LocalInventory


def check_local_socket(port: int, protocol: str = "TCP") -> LocalInventory:
    """
    Inspecciona si hay un socket escuchando en el puerto y protocolo especificados.
    """

   

    #Definitmos los argumentos del comando
    flags = ['ss', '-H', '-l', '-n'] 
    #Usamos las variables de la funcion para ejecutar el codigo comparando el valor de protocolo
    if protocol == "TCP":
     flags.append("-t")
    elif protocol == "UDP":
       flags.append("-u")
       #Con subproces sacamos la salida del comando de codigo a consola, el resultado del valor de protocolo le va a usar el string de "flag" segun el caso
    result = subprocess.run(flags, capture_output=True, text=True)
    #devuelve el valor del if al acabar el recorrido
    raw_output = result.stdout
    


    
    for line in raw_output.splitlines():
      columns = line.split()
      local_address = columns[3] 
      bind_ip, port_str = local_address.rsplit(":", 1)
      if int(port_str) == port:
       return LocalInventory(is_listening=True, bind_address=bind_ip)
    return LocalInventory(is_listening=False, bind_address=bind_ip)


