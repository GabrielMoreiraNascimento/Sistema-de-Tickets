import tkinter as tk
from tkinter import messagebox
import mysql.connector
from connect import start_connection

# ---------- Funções do sistema ----------

def FazerTicket():
    nome = entry_nome.get()
    email = entry_email.get()
    descricao = text_descricao.get("1.0", tk.END).strip()

    if not nome or not email or not descricao:
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return

    mydb = start_connection()
    mycursor = mydb.cursor()

    sql = "INSERT INTO `tickets`(`nome_cliente`, `email_cliente`, `descricao_problema`,`status`) VALUES (%s,%s,%s,%s)"
    valores = (nome, email, descricao, "Pendente")

    try:
        mycursor.execute(sql, valores)
        mydb.commit()
        messagebox.showinfo("Sucesso", "Ticket inserido com sucesso!")
        entry_nome.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        text_descricao.delete("1.0", tk.END)
    except mysql.connector.Error as err:
        messagebox.showerror("Erro", f"Erro: {err}")
    finally:
        mycursor.close()
        mydb.close()

def VerTickets():
    mydb = start_connection()
    mycursor = mydb.cursor(dictionary=True)
    mycursor.execute("SELECT * FROM tickets")
    tickets = mycursor.fetchall()
    mycursor.close()
    mydb.close()

    text_tickets.delete("1.0", tk.END)
    if not tickets:
        text_tickets.insert(tk.END, "Nenhum ticket cadastrado.\n")
    else:
        for ticket in tickets:
            text_tickets.insert(tk.END,
                f"ID: {ticket['id']} | Nome: {ticket['nome_cliente']} | "
                f"Email: {ticket['email_cliente']} | Status: {ticket['status']} | "
                f"Descrição: {ticket['descricao_problema']}\n"
            )

def AtualizarTicket():
    ticket_id = entry_update.get()
    if not ticket_id.isdigit():
        messagebox.showwarning("Atenção", "Digite um ID válido!")
        return

    ticket_id = int(ticket_id)
    mydb = start_connection()
    mycursor = mydb.cursor()
    try:
        sql = "UPDATE tickets SET status = %s WHERE id = %s"
        valores = ("Resolvido", ticket_id)
        mycursor.execute(sql, valores)
        mydb.commit()
        if mycursor.rowcount == 0:
            messagebox.showinfo("Aviso", "Nenhum ticket encontrado com esse ID.")
        else:
            messagebox.showinfo("Sucesso", "Ticket atualizado com sucesso!")
            entry_update.delete(0, tk.END)
    except mysql.connector.Error as err:
        messagebox.showerror("Erro", f"Erro: {err}")
    finally:
        mycursor.close()
        mydb.close()

def RemoverTicket():
    ticket_id = entry_remove.get()
    if not ticket_id.isdigit():
        messagebox.showwarning("Atenção", "Digite um ID válido!")
        return

    ticket_id = int(ticket_id)
    mydb = start_connection()
    mycursor = mydb.cursor()
    try:
        sql = "DELETE FROM tickets WHERE id = %s"
        mycursor.execute(sql, (ticket_id,))
        mydb.commit()
        if mycursor.rowcount == 0:
            messagebox.showinfo("Aviso", "Nenhum ticket encontrado com esse ID.")
        else:
            messagebox.showinfo("Sucesso", "Ticket removido com sucesso!")
            entry_remove.delete(0, tk.END)
    except mysql.connector.Error as err:
        messagebox.showerror("Erro", f"Erro: {err}")
    finally:
        mycursor.close()
        mydb.close()

# ---------- Interface Tkinter ----------

root = tk.Tk()
root.title("Sistema de Tickets")
root.geometry("800x600")

# ===== Fazer Ticket =====
frame_ticket = tk.LabelFrame(root, text="Fazer Ticket", padx=10, pady=10)
frame_ticket.pack(padx=10, pady=10, fill="x")

tk.Label(frame_ticket, text="Nome:").grid(row=0, column=0, sticky="w")
entry_nome = tk.Entry(frame_ticket, width=50)
entry_nome.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_ticket, text="Email:").grid(row=1, column=0, sticky="w")
entry_email = tk.Entry(frame_ticket, width=50)
entry_email.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_ticket, text="Descrição:").grid(row=2, column=0, sticky="nw")
text_descricao = tk.Text(frame_ticket, width=50, height=5)
text_descricao.grid(row=2, column=1, padx=5, pady=5)

btn_fazer = tk.Button(frame_ticket, text="Enviar Ticket", command=FazerTicket)
btn_fazer.grid(row=3, column=1, pady=5, sticky="e")

# ===== Ver Tickets =====
frame_ver = tk.LabelFrame(root, text="Ver Tickets", padx=10, pady=10)
frame_ver.pack(padx=10, pady=10, fill="both", expand=True)

btn_ver = tk.Button(frame_ver, text="Atualizar Lista de Tickets", command=VerTickets)
btn_ver.pack(pady=5)

text_tickets = tk.Text(frame_ver, height=10)
text_tickets.pack(fill="both", expand=True)

# ===== Atualizar Ticket =====
frame_update = tk.LabelFrame(root, text="Atualizar Ticket", padx=10, pady=10)
frame_update.pack(padx=10, pady=10, fill="x")

tk.Label(frame_update, text="ID do Ticket:").grid(row=0, column=0, sticky="w")
entry_update = tk.Entry(frame_update, width=20)
entry_update.grid(row=0, column=1, padx=5, pady=5)

btn_update = tk.Button(frame_update, text="Marcar como Resolvido", command=AtualizarTicket)
btn_update.grid(row=0, column=2, padx=5, pady=5)

# ===== Remover Ticket =====
frame_remove = tk.LabelFrame(root, text="Remover Ticket", padx=10, pady=10)
frame_remove.pack(padx=10, pady=10, fill="x")

tk.Label(frame_remove, text="ID do Ticket:").grid(row=0, column=0, sticky="w")
entry_remove = tk.Entry(frame_remove, width=20)
entry_remove.grid(row=0, column=1, padx=5, pady=5)

btn_remove = tk.Button(frame_remove, text="Remover Ticket", command=RemoverTicket)
btn_remove.grid(row=0, column=2, padx=5, pady=5)

root.mainloop()
