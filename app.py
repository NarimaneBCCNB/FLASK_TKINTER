from flask import Flask,render_template,request,redirect,url_for,session#importer les bibliotheques necessaires
import tkinter as tk
import string,random,threading
from tkinter import messagebox

app=Flask(__name__)#créer une application flask 
app.secret_key = "votre_cle_secrete"


@app.route("/")#définit l'URL principale (/)
def acceuil():#definir la fonctio d'acceuil 
    return render_template("login.html")#deriger vers la page login.html 

@app.route("/login",methods=['POST','GET'])#lURL de la page login.html
def login():#definir la fonction login de la page web login.html 
    print(session)
    if request.method=="POST":#verifier si la methode egale a post 
        username=request.form.get('username')#recuperer la valeur de username dans le formulaire de la page login 
        password=request.form.get('password')#recuperer la valeur de password dans le formulaire de la page login 
        if session :
                if username =="user1" and password ==session.get('password'):#verifier si le nom d'utilisateur egale a user1 et le mot de passe egale a pass1 
                   session['username']=username#stocker la valeur de username dans la session 
                   session['password']=password#stocker la valeur de mot de passe  dans la session 
                   return redirect(url_for("change_password"))#diriger vers la page change_password si la condition est vrai 
                else :
                  return render_template("login.html",error="Identifiants incorrects")#si la condition n'est pas verifier afficher un erreur au niveau de la page login 
        else :
            if username =="user1" and password =="pass1":#verifier si le nom d'utilisateur egale a user1 et le mot de passe egale a pass1 
                session['username']=username#stocker la valeur de username dans la session 
                session['password']=password#stocker la valeur de mot de passe  dans la session 
                return redirect(url_for("change_password"))#diriger vers la page change_password si la condition est vrai
            else :
                  return render_template("login.html",error="Identifiants incorrects")#si la condition n'est pas verifier afficher un erreur au niveau de la page login 
        
    return render_template("login.html")#retourner vers la page login 


#*************************************partie Tkinter ***********************************************************#
def tkinter_window():#definir nr fonction tkinter_window()
    root=tk.Tk()##creer une interface graphique 
    root.title("Générateur de mot de passe ")#donner un titre a la fenetre 
    root.geometry("400x200")#dimentionner la fenetre 
    label1=tk.Label(root,text="mot de passe générer :")#creer un label1 pour afficher lmot de passe generer
    label1.pack(pady=10)#utiliser pack()pour positionner le label1 
    label=tk.Label(root,text="")#creer un label pour afficher le mot de passe 
    label.pack(pady=10)#utiliser pack()pour positionner le label
    def generate_password():#definir une fonction generate_password
       password=""#initialiser le mot de passe 
       chaines=string.ascii_lowercase+string.ascii_uppercase+string.punctuation+string.digits#creer une chaine avec une combinaison des caractere minuscukle majuscule chiffre symbole 
       for i in range(12):#utiliser la boucle for pour generer un mot depasse de taille 12 
             password=password+random.choice(chaines)#concatener les caractere , caractere par caractere
       label.config(text=password)  #afficher le resultat du mot de passe au niveau de label   
       return password#la fonction retourn une valeur de mot de passe 
    button1=tk.Button(root,text="régénérer",command=generate_password)#creer un button et associer une fonction generate_password  a l'aide de mot cle  command  
    button1.pack(pady=10)#positionner le button dans linterface tkinter 
    def clipboard():#definir une fonction clipboard
        root.clipboard_clear()#vider le clipboard 
        root.clipboard_append(generate_password())#ajouter le mot de passe generer au clip_board 
        messagebox.showinfo("succès","mot de passe copier !")#afficher un message au niveau de messagebox 
    
    button2=tk.Button(root,text="copier",command=clipboard)#creer la deuxieme button de clip_board pour copier le mot de passe 
    button2.pack(pady=10)# positionner le button 2 dans linterface 
    root.mainloop()#fonction main qui permet d'afficher linterface graphique 
@app.route("/run",methods=['POST','GET'])  #definir la route afficher la fenetre tkinter   
def run_thread_tkinter():#definir une fonction qui permet d'executer le thread tkinter 
    thread=threading.Thread(target=tkinter_window)#creer un thread et associer au interface tkinter 
    thread.daemon=True#lorsque app flask s'arrete il s'arrete
    thread.start()#lancer le thread 
    return redirect(url_for("change_password"))#rediriger vers la page change_password 

@app.route("/change_password", methods=['POST','GET'])#definir une fonction changer le mot de passe
def change_password():#definir la fonction change password 
     if request.method=='POST':#verifier s'il s'agit de la methode POST 
        action=request.form.get("action")#verifier l'action si changer ou deconnecter 
        nouveau_password=request.form.get("password")#recuperer la valeur du mot de passe 
        print(action)
        print("Mot de passe actuel dans la session : ", session.get('password'))
        if action=="changer" and session.get('username') == 'user1':#verifier s'il sagit de changer et si on est dans la meme session 
           if nouveau_password:  # Vérifie si le champ est rempli
                session['password'] = nouveau_password  # Change le mot de passe
                print("cette session avec nouveau password",session)
                return render_template('change_password.html', message="le mot de passe est changé avec succé !") #rediriger vers la page de confirmation 
           else:
                return "Erreur : Le mot de passe ne peut pas être vide."#afficher un erreur si le mot de passe est vide 

         
        elif action=="deconnecter":#s'il sagit daction deconnecter alors on passe vers la session logout 
           return redirect(url_for('logout'))
     return render_template("change_password.html")#rediriger vers la page html change-password 


@app.route("/logout")#edfinir la route de deconnection 
def logout():#definir la fonction de deconnection 
    session.pop('username',None)#vider la session 
    return render_template("login.html")#rediriger vers la page login 

if __name__=='__main__':
    app.run(debug=True)# Demarre le serveur local 
 