import grpc
import unary_pb2
import unary_pb2_grpc

def check_system_status():
    server_address = 'localhost:50051'
    channel = grpc.insecure_channel(server_address)
    
    stub = unary_pb2_grpc.SystemMonitorStub(channel)
    
    request = unary_pb2.StatusRequest(system_name="Banco de Dados")
    
    print(f"Enviando requisição Unary para verificar: {request.system_name}")
    response = stub.CheckStatus(request)
    
    status_text = "Online" if response.is_online else "Offline"
    print(f"Status recebido: {status_text}")
    print(f"Detalhes: {response.message}")

if __name__ == '__main__':
    check_system_status()