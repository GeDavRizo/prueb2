import asyncio
import websockets
import socket
import json

# Configuración del servidor WebSocket
WS_PORT = 8080

# Configuración para enviar a Pure Data (UDP)
PUREDATA_IP = '127.168.0.5'  # localhost
PUREDATA_PORT = 9000       # Debe coincidir con el puerto de udpreceive en Pure Data

async def handler(websocket):
    print(f"Conexión WebSocket establecida desde {websocket.remote_address}")
    try:
        async for message in websocket:
            print(f"Mensaje recibido: {message}")  # <-- Agrega este print
            try:
                data = json.loads(message)
                x = data['x']
                y = data['y']
                print(f"Recibidas coordenadas de la web: X={x}, Y={y}")
                
                # Prepara el mensaje para Pure Data. 
                # Pure Data espera mensajes tipo 'simbolo valor valor;'
                udp_message = f"coords {x} {y};"
                
                # Envía los datos a Pure Data via UDP
                with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp_sock:
                    udp_sock.sendto(udp_message.encode(), (PUREDATA_IP, PUREDATA_PORT))
            except json.JSONDecodeError:
                print("Error decodificando el JSON.")
    except websockets.exceptions.ConnectionClosed as e:
        print(f"Conexión cerrada: {e}")

async def main():
    async with websockets.serve(handler, "0.0.0.0", WS_PORT):
        print(f"Servidor WebSocket escuchando en ws://0.0.0.0:{WS_PORT}")
        await asyncio.Future()  # Mantiene el servidor corriendo

if __name__ == "__main__":
    asyncio.run(main())