from concurrent import futures
import grpc
import quiz_pb2
import quiz_pb2_grpc

class QuizServiceServicer(quiz_pb2_grpc.QuizServiceServicer):
    
    def DiscoverGenre(self, request_iterator, context):
        print("[Servidor] Um novo usuário iniciou o Quiz. Aguardando respostas...")
        
        pontuacao = {"A": 0, "B": 0, "C": 0}
        
        for resposta in request_iterator:
            escolha = resposta.user_choice.upper()
            if escolha in pontuacao:
                pontuacao[escolha] += 1
            print(f"[Servidor] Recebida resposta para a {resposta.question_id}: Alternativa {escolha}")
            
        print("[Servidor] O cliente finalizou o quiz. Calculando resultado...")
        
        vencedor = max(pontuacao, key=pontuacao.get)
        
        if vencedor == "A":
            resultado = ("Rock / Metal", "Você gosta de energia alta, guitarras distorcidas.")
        elif vencedor == "B":
            resultado = ("Eletrônica / Pop", "Você prefere batidas dançantes, sintetizadores e músicas vibrantes.")
        else:
            resultado = ("Clássica / Jazz", "Você prefere composições complexas e instrumentos acústicos.")
            
        return quiz_pb2.QuizResult(
            genre=resultado[0],
            description=resultado[1]
        )

def serve():
    worker_pool = futures.ThreadPoolExecutor(max_workers=10)
    server = grpc.server(worker_pool)
    quiz_pb2_grpc.add_QuizServiceServicer_to_server(QuizServiceServicer(), server)
    
    server.add_insecure_port('[::]:50051')
    print("Servidor de Quiz (Client Streaming) iniciado na porta [::]:50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()