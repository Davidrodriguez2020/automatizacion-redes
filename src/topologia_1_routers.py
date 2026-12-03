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

    print("\n===== CONFIGURANDO NOMBRE DEL ROUTER =====")

    writer.write("configure terminal\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("hostname R1\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("end\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    respuesta = await reader.read(4096)
    print(respuesta)

    print("\n===== CONFIGURANDO INTERFACES =====")

    writer.write("configure terminal\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("interface gigabitEthernet 0/0\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("ip address 192.168.10.1 255.255.255.0\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("no shutdown\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("exit\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("interface gigabitEthernet 0/1\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("ip address 192.168.43.2 255.255.255.0\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("no shutdown\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("exit\r\n")
    await writer.drain()

    await asyncio.sleep(1)

    writer.write("end\r\n")
    await writer.drain()

    await asyncio.sleep(2)

    respuesta = await reader.read(4096)
    print(respuesta)

    print("\n===== CONSULTANDO ESTADO DE LAS INTERFACES =====")

    writer.write("show ip interface brief\r\n")
    await writer.drain()

    await asyncio.sleep(2)

    respuesta = await reader.read(4096)

    print("\n===== ESTADO DEL ROUTER =====")
    print(respuesta)


    writer.close()
    await asyncio.sleep(1)

    print("\nConexión cerrada.")


asyncio.run(conectar_router())