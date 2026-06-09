import time
from concurrent import futures
import grpc
import ascii_pb2
import ascii_pb2_grpc
import os

class ArtStreamerServicer(ascii_pb2_grpc.ArtStreamerServicer):
    
    def DownloadArt(self, request, context):
        print(f"[Servidor] Iniciando transmissão de imagem ASCII para o cliente: {request.client_name}")
        
        try:
            with open('ascii-art.txt', 'r', encoding='utf-8') as arquivo:
                for linha in arquivo:
                    
                    if not context.is_active():
                        print("[Servidor] Cliente abortou a conexão.")
                        break
                    
                    linha_formatada = linha.rstrip('\n')
                    
                    yield ascii_pb2.ArtLine(line_content=linha_formatada)
                    
                    time.sleep(0.05)
                    
            print("[Servidor] Transmissão concluída com sucesso.")
            
        except FileNotFoundError:
            mensagem_erro = "Erro: Arquivo 'ascii-art.txt' não encontrado no servidor."
            print(f"[Servidor] {mensagem_erro}")
            yield ascii_pb2.ArtLine(line_content=f"[Falha no Sistema] {mensagem_erro}")

def serve():
    worker_pool = futures.ThreadPoolExecutor(max_workers=10)
    server = grpc.server(worker_pool)
    ascii_pb2_grpc.add_ArtStreamerServicer_to_server(ArtStreamerServicer(), server)
    
    server.add_insecure_port('[::]:50051')
    print("Servidor (Server Streaming) iniciado na porta [::]:50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()