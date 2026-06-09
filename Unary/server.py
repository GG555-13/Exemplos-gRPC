from concurrent import futures
import grpc
import unary_pb2
import unary_pb2_grpc

class SystemMonitorServicer(unary_pb2_grpc.SystemMonitorServicer):
    
    def CheckStatus(self, request, context):
        target_system = request.system_name
        
        if target_system == "Banco de Dados":
            return unary_pb2.StatusResponse(
                is_online=True, 
                message="Operação normal."
            )
            
        return unary_pb2.StatusResponse(
            is_online=False, 
            message="Sistema não reconhecido ou inativo."
        )

def serve():
    worker_pool = futures.ThreadPoolExecutor(max_workers=10)
    server = grpc.server(worker_pool)
    
    unary_pb2_grpc.add_SystemMonitorServicer_to_server(SystemMonitorServicer(), server)
    
    server_address = '[::]:50051'
    server.add_insecure_port(server_address)
    
    print(f"Servidor Unary RPC iniciado na porta {server_address}")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()