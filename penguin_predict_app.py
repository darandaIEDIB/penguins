import pickle
from flask import Flask, jsonify, request
from penguin_predict_service import predict_single

app = Flask('penguin-predict')

with open('models/penguin_rLogistic-model.pck', 'rb') as lr:
    lrdv, lrmodel = pickle.load(lr)

with open('models/penguin_svm-model.pck', 'rb') as svm:
    svmdv, svmmodel = pickle.load(svm)

with open('models/penguin_tree-model.pck', 'rb') as tree:
    treemdv, treemodel = pickle.load(tree)    

with open('models/penguin_kNN-model.pck', 'rb') as knn:
    knnmdv, knnmodel = pickle.load(knn)     

@app.route('/predict-lr', methods=['POST'])
def predict_lr():
    penguin = request.get_json()

       
    prediction = predict_single(penguin, lrdv, lrmodel)
    
    #Pasar specie a a string
    species_map = {0:'Adelie', 1:'Chinstrap', 2:'Gentoo'}

    result = {
        'specie_int': int(prediction),
        'specie': species_map[int(prediction)]
    }

    return jsonify(result)


@app.route('/predict-svm', methods=['POST'])
def predict_svm():
    penguin = request.get_json()

       
    prediction = predict_single(penguin, svmdv, svmmodel)
    
    #Pasar specie a a string
    species_map = {0:'Adelie', 1:'Chinstrap', 2:'Gentoo'}

    result = {
        'specie_int': int(prediction),
        'specie': species_map[int(prediction)]
    }

    return jsonify(result)

@app.route('/predict-tree', methods=['POST'])
def predict_tree():
    penguin = request.get_json()

       
    prediction = predict_single(penguin, treemdv, treemodel)
    
    #Pasar specie a a string
    species_map = {0:'Adelie', 1:'Chinstrap', 2:'Gentoo'}

    result = {
        'specie_int': int(prediction),
        'specie': species_map[int(prediction)]
    }

    return jsonify(result)

@app.route('/predict-knn', methods=['POST'])
def predict_knn():
    penguin = request.get_json()

       
    prediction = predict_single(penguin, knnmdv, knnmodel)
    
    #Pasar specie a a string
    species_map = {0:'Adelie', 1:'Chinstrap', 2:'Gentoo'}

    result = {
        'specie_int': int(prediction),
        'specie': species_map[int(prediction)]
    }

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True, port=8000)