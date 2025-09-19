import mysql.connector
import smtplib

from connect import start_connection

mydb = mysql.connector.connect(
host="localhost",
user="root",
password="",
database="bd_tickets"
    )

mycursor = mydb.cursor()

def FazerTicket():

    while True:
        nome= input("\nQual seu nome: ")
        email= input(f"Qual seu email: ")
        descricao= input("Diga-nos sobre o problema: ")

        def insert_db(mydb, mycursor):
            try:
                sql = "INSERT INTO `tickets`(`nome_cliente`, `email_cliente`, `descricao_problema`,`1`) VALUES (%s,%s,%s,%s)"

                valores = (nome,email,descricao,"pendente")

                mycursor.execute(sql, valores)
                mydb.commit()

                print("Registo inserido com sucesso!")
                
            except mysql.connector.Error as err:
                print(f"Erro: {err}")

        mydb = start_connection()

        mycursor = mydb.cursor()
        
        insert_db(mydb, mycursor)

        break

def VerTickets():
    mydb = start_connection()
    mycursor = mydb.cursor(dictionary=True)
    
    mycursor.execute("SELECT * FROM tickets")
    tickets = mycursor.fetchall()

    if not tickets:
            print("Nenhuma ticket cadastrado.")
            mycursor.close()
            mydb.close()
            return []
    
    print("\nTickets: ")
    for i, ticket in enumerate(tickets):
            print(f"{i + 1} - Id: {ticket['id']} Nome do Cliente: {ticket['nome_cliente']} | Email do Cliente: {ticket['email_cliente']} | Descrição do problema: {ticket['descricao_problema']} | Status: {ticket['status']}")

def AtualizarTicket():
    mydb = start_connection()
    mycursor = mydb.cursor(dictionary=True)
    
    mycursor.execute("SELECT * FROM tickets")
    tickets = mycursor.fetchall()

    if not tickets:
            print("Nenhuma ticket cadastrado.")
            mycursor.close()
            mydb.close()
            return []
    
    print("\nTickets: ")
    for i, ticket in enumerate(tickets):
            print(f"{i + 1} - Id: {ticket['id']} Nome do Cliente: {ticket['nome_cliente']} | Email do Cliente: {ticket['email_cliente']} | Descrição do problema: {ticket['descricao_problema']} | Status: {ticket['status']}")

    try:
        id = int(input("Qual o id do ticket que deseja atualizar?"))

        sql = ("UPDATE tickets SET status = %s WHERE id = %s")
        values =("Resolvido", id)

        mycursor.execute(sql,values)
        mydb.commit()

        if mycursor.rowcount == 0:
            print("Nenhum ticket encontrado com esse ID.")
        else:
            print("Ticket atualizado com sucesso!")

            mycursor.execute("SELECT nome_cliente, email_cliente FROM tickets WHERE id = %s", (id,))
            cliente = mycursor.fetchone()

            if cliente:
                destinatario = cliente["email_cliente"]
                nome = cliente["nome_cliente"]

                # Configuração do servidor de e-mail
                server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
                server.login("gabrimoreira7@gmail.com", "ltwc mzzb gdwr geyb")

                assunto = "Seu ticket foi resolvido!"
                mensagem = f"Subject: {assunto}\n\nOlá {nome},\n\nO seu ticket foi resolvido!"

                server.sendmail("gabrimoreira7@gmail.com", destinatario, mensagem.encode("utf-8"))
                server.quit()

                print(f"E-mail enviado para {destinatario} com sucesso!")

    except mysql.connector.Error as err:
        print(f"Erro: {err}")

    mycursor.close()
    mydb.close()

def RemoverTicket():

    db = start_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM tickets")
    tickets = cursor.fetchall()

    if not tickets:
        print("Nenhuma ticket cadastrado.")
        return

    print("\nTickets cadastrados:")
    for i, ticket in enumerate(tickets):
        print(f"{i + 1} - {ticket['nome_cliente']} | {ticket['email_cliente']} | Status: {ticket['status']} | ID: {ticket['id']}")

    id = int(input("Qual o id do ticket que deseja deletar?"))

    ids_validos = [s['id'] for s in tickets]
    if id not in ids_validos:
        print("ID de ticket inválido.")
        return

    sql = "DELETE FROM tickets WHERE id = %s"

    cursor.execute(sql,(id,))
    db.commit()

    print("Ticket deletada com sucesso.")
    cursor.close()
    db.close()

def main():
    op=int(input("\n\n\n1-Fazer um ticket\n2-Ver tickets" \
    "\n3-Atualizar um ticket\n4-Remover um ticket\nAguardando: "))
    if op==1:
        FazerTicket()
        op=int(input("1 - Voltar ao Menu | 0 - Encerrar o programa\nAguardando: "))
        if op==1:
            main()
        else:
            print("Encerrando...")

    if op==2:
        VerTickets()

        op=input("1 - Voltar ao Menu | 0 - Encerrar o programa\nAguardando: ")
        if op=="1":
            main()
        else:
            print("Encerrando...")

    if op==3:
        AtualizarTicket()

        op=input("1 - Voltar ao Menu | 0 - Encerrar o programa\nAguardando: ")
        if op=="1":
            main()
        else:
            print("Encerrando...")

    if op==4:
        RemoverTicket()

        op=input("1 - Voltar ao Menu | 0 - Encerrar o programa\nAguardando: ")
        if op=="1":
            main()
        else:
            print("Encerrando...")

main()
