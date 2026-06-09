import grpc
import quiz_pb2
import quiz_pb2_grpc

def gerar_respostas():
    perguntas = [
        ("Pergunta 1", "Como você prefere o ritmo da música?\n[A] Rápido e agressivo\n[B] Dançante e constante\n[C] Calmo e complexo"),
        ("Pergunta 2", "Qual instrumento mais te atrai?\n[A] Guitarra Elétrica\n[B] Sintetizador / Computador\n[C] Violino ou Piano"),
        ("Pergunta 3", "Onde você prefere escutar música?\n[A] Em um show lotado\n[B] Em uma balada\n[C] Em casa, relaxando")
    ]
    
    print("=== Qual o seu gênero musical favorito? ===\n")
    
    for id_pergunta, texto_pergunta in perguntas:
        print(texto_pergunta)
        escolha = input("Digite sua escolha (A/B/C): ").strip().upper()
        
        while escolha not in ["A", "B", "C"]:
            escolha = input("Opção inválida. Digite A, B ou C: ").strip().upper()
            
        print("-" * 40)
        
        yield quiz_pb2.Answer(question_id=id_pergunta, user_choice=escolha)

def executar_quiz():
    channel = grpc.insecure_channel('localhost:50051')
    stub = quiz_pb2_grpc.QuizServiceStub(channel)
    
    try:
        resultado = stub.DiscoverGenre(gerar_respostas())
        
        print("\n=== RESULTADO ===")
        print(f"Seu Gênero Favorito: {resultado.genre}")
        print(f"Descrição: {resultado.description}")
        print("=============================")
            
    except grpc.RpcError as e:
        print(f"\n[Erro na comunicação]: {e.details()}")

if __name__ == '__main__':
    executar_quiz()