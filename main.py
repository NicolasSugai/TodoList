import argparse
from gerenciador import GerenciadorDeTarefas

def main():
    parser = argparse.ArgumentParser(description="Gerenciador de Tarefas")

    subparsers = parser.add_subparsers(dest="comando", help="Comandos disponíveis")

    parser_adicionar = subparsers.add_parser("adicionar", help="Adicionar uma nova tarefa")
    parser_adicionar.add_argument("titulo", type=str, help="Título da tarefa")
    parser_adicionar.add_argument("descricao", type=str, help="Descrição da tarefa")
    parser_adicionar.add_argument("data_vencimento", type=str, help="Data de vencimento da tarefa")

    parser_listar = subparsers.add_parser("listar", help="Listar tarefas")
    parser_listar.add_argument("--status", type=str, choices=["pendente", "concluida"], help="Filtrar por status da tarefa")

    parser_editar = subparsers.add_parser("editar", help="Editar uma tarefa existente")
    parser_editar.add_argument("indice", type=int, help="Índice da tarefa a ser editada")
    parser_editar.add_argument("--titulo", type=str, help="Novo título da tarefa")  
    parser_editar.add_argument("--descricao", type=str, help="Nova descrição da tarefa")
    parser_editar.add_argument("--data_vencimento", type=str, help="Nova data de vencimento da tarefa")

    parser_remover = subparsers.add_parser("remover", help="Remover uma tarefa")
    parser_remover.add_argument("indice", type=int, help="Índice da tarefa a ser removida")

    parser_concluir = subparsers.add_parser("concluir", help="Marcar uma tarefa como concluída")
    parser_concluir.add_argument("indice", type=int, help="Índice da tarefa a ser marcada como concluída")

    args = parser.parse_args()
    gerenciador = GerenciadorDeTarefas()

    if args.comando == "adicionar":
        gerenciador.adicionar_tarefa(args.titulo, args.descricao, args.data_vencimento)
    elif args.comando == "listar":
        gerenciador.listar_tarefas(status=args.status)
    elif args.comando == "editar":
        gerenciador.editar_tarefa(args.indice, titulo=args.titulo, descricao=args.descricao, data_venc=args.data_vencimento)
    elif args.comando == "remover":
        gerenciador.remover_tarefa(args.indice) 
    elif args.comando == "concluir":
        gerenciador.marcar_concluida(args.indice)
    else:
        parser.print_help()   

if __name__ == "__main__":
    main()