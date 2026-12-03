import asyncio
import telnetlib3
import getpass

HOST = "192.168.43.2"
PORT = 23
USERNAME = "admin"
PASSWORD = getpass.getpass("Contraseña del router: ")


async def conectar_router():
    print(f"Conectando a {HOST}:{PORT}...")

    reader, writer = await telnetlib3.open_connection(
        host=HOST,
        port=PORT,
    )

    print("Conexión Telnet establecida.")

    respuesta = await reader.read(1024)
    print(respuesta)

    writer.write(USERNAME + "\r\n")
    await writer.drain()

    respuesta = await reader.read(1024)
    print(respuesta)

    writer.write(PASSWORD + "\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    respuesta = await reader.read(4096)
    print(respuesta)

    print("\n===== EJECUTANDO: show ip interface brief =====")

    writer.write("show ip interface brief\r\n")
    await writer.drain()

    await asyncio.sleep(2)

    respuesta = await reader.read(4096)

    print("\n===== RESPUESTA DE LAS INTERFACES =====")
    print(respuesta)

    print("\n===== EJECUTANDO: show ip route =====")

    writer.write("show ip route\r\n")
    await writer.drain()

    await asyncio.sleep(2)

    respuesta = await reader.read(4096)

    print("\n===== TABLA DE ENRUTAMIENTO =====")
    print(respuesta)

    writer.close()
    await asyncio.sleep(1)

    print("\nConexión cerrada.")


asyncio.run(conectar_router())