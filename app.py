from flask import Flask , jsonify , request 
app = Flask(__name__)
livres = [
    {
        'id': 1,
        'titre': 'reseau',
        'auteur': 'a1' ,        
        'annee': 1995,
    },
    {
        'id': 2,
         'titre': 'Architecture repartie',
                    'auteur': 'a2' ,        
                    'annee': 2010,
    },


    {
                    'id': 3,
                    'titre': 'bdd',
                    'auteur': 'a3' ,        
                    'annee': 2000,
     }
              
]

@app.route('/apiBib/livres', methods=['GET'])
def ListeLivres():
  return jsonify(livres)

@app.route('/apiBib/livres/<int:id>', methods=['GET'])
def getLivre(id):
  for livre in livres:
   if livre["id"]==id:
    return jsonify(livre)
  return jsonify({"erreur":"livre non disponible",}),404 

@app.route('/apiBib/livres', methods=['POST'])
def ajouterLivre():
 donnee=request.get_json()
 newLivre={
  "id":len(livres)+1,
  "titre":donnee["titre"],
  "auteur":donnee["auteur"],
  "annee":donnee["annee"]

 }
 livres.append(newLivre)
 return jsonify(newLivre),201
        
if __name__ == '__main__':
  app.run(host="0.0.0.0",port=5555,debug=True)



 