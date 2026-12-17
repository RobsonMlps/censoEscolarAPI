from flask import Flask, jsonify, request
from helper.file.json import  read, write
from model.instituicaoensino import InstituicaoEnsino


app = Flask(__name__)

ARQUIVO_INSTITUICOES = "instituicoes.json"
ARQUIVO_USUARIOS = "usuarios.json"


def _listar_instituicoes() -> list[InstituicaoEnsino]:
    dataset = read(ARQUIVO_INSTITUICOES)
    return [
        InstituicaoEnsino(
            row.get("id"),
            row.get("no_entidade"),
            row.get("co_entidade"),
            row.get("qt_mat_bas"),
        )
        for row in dataset
    ]



@app.get("/")
def index():
    return {"versao": "0.0.1"}, 200


@app.get("/health")
def health():
    return {"health": "ok"}, 200



@app.get("/instituicoesensino")
def get_all_instituicoes():
    instituicoes = _listar_instituicoes()
    co_entidade = request.args.get("co_entidade") or request.args.get("co_inep")

    if co_entidade is not None:
        filtradas = [
            item.toDict()
            for item in instituicoes
            if str(item.co_entidade) == str(co_entidade)
        ]
        return jsonify(filtradas), 200

    return jsonify([item.toDict() for item in instituicoes]), 200


@app.get("/instituicoesensino/<int:id>")
def get_by_id_instituicao(id: int):
    instituicoes = _listar_instituicoes()
    for item in instituicoes:
        if int(item.id) == id:
            return jsonify(item.toDict()), 200
    return {"erro": "Instituição não encontrada"}, 404


@app.post("/instituicoesensino")
def post_instituicao():
    data = request.get_json(silent=True) or {}
    co_entidade = data.get("co_entidade") if data.get("co_entidade") is not None else data.get("co_inep")
    no_entidade = data.get("no_entidade")
    qt_mat_bas = data.get("qt_mat_bas", 0)

    if not no_entidade or co_entidade is None:
        return {"erro": "Campos 'no_entidade' e 'co_entidade' são obrigatórios"}, 400

    dataset = read(ARQUIVO_INSTITUICOES)
    novo_id = next_id(dataset)

    nova_inst = InstituicaoEnsino(
        novo_id,
        str(no_entidade),
        str(co_entidade),
        int(qt_mat_bas),
    )
    dataset.append(nova_inst.toDict())
    write(ARQUIVO_INSTITUICOES, dataset)

    return jsonify(nova_inst.toDict()), 201


@app.put("/instituicoesensino/<int:id>")
def put_instituicao(id: int):
    data = request.get_json(silent=True) or {}
    dataset = read(ARQUIVO_INSTITUICOES)

    for indice, row in enumerate(dataset):
        if int(row.get("id", -1)) == id:
            co_entidade = (
                data["co_entidade"]
                if "co_entidade" in data
                else data.get("co_inep", row.get("co_entidade"))
            )
            atualizado = {
                "id": id,
                "no_entidade": data.get("no_entidade", row.get("no_entidade")),
                "co_entidade": str(co_entidade) if co_entidade is not None else None,
                "qt_mat_bas": int(data.get("qt_mat_bas", row.get("qt_mat_bas", 0))),
            }
            dataset[indice] = atualizado
            write(ARQUIVO_INSTITUICOES, dataset)
            return jsonify(atualizado), 200

    return {"erro": "Instituição não encontrada"}, 404


@app.delete("/instituicoesensino/<int:id>")
def delete_instituicao(id: int):
    dataset = read(ARQUIVO_INSTITUICOES)
    filtrados = [row for row in dataset if int(row.get("id", -1)) != id]

    if len(filtrados) == len(dataset):
        return {"erro": "Instituição não encontrada"}, 404

    write(ARQUIVO_INSTITUICOES, filtrados)
    return {"mensagem": "Instituição removida com sucesso"}, 200


@app.get("/usuarios")
def get_all_usuarios():
    usuarios = read(ARQUIVO_USUARIOS)
    email = request.args.get("email")
    if email:
        usuarios = [u for u in usuarios if str(u.get("email", "")).lower() == email.lower()]
    return jsonify(usuarios), 200


@app.get("/usuarios/<int:id>")
def get_by_id_usuario(id: int):
    usuarios = read(ARQUIVO_USUARIOS)
    for usuario in usuarios:
        if int(usuario.get("id", -1)) == id:
            return jsonify(usuario), 200
    return {"erro": "Usuário não encontrado"}, 404


@app.post("/usuarios")
def post_usuario():
    data = request.get_json(silent=True) or {}
    nome = data.get("nome")
    email = data.get("email")

    if not nome or not email:
        return {"erro": "Campos 'nome' e 'email' são obrigatórios"}, 400

    usuarios = read(ARQUIVO_USUARIOS)
    novo_usuario = {
        "id": next_id(usuarios),
        "nome": str(nome).strip(),
        "email": str(email).strip(),
        "ativo": bool(data.get("ativo", True)),
    }
    usuarios.append(novo_usuario)
    write(ARQUIVO_USUARIOS, usuarios)

    return jsonify(novo_usuario), 201


@app.put("/usuarios/<int:id>")
def put_usuario(id: int):
    data = request.get_json(silent=True) or {}
    usuarios = read(ARQUIVO_USUARIOS)

    for indice, usuario in enumerate(usuarios):
        if int(usuario.get("id", -1)) == id:
            atualizado = {
                "id": id,
                "nome": str(data.get("nome", usuario.get("nome"))).strip(),
                "email": str(data.get("email", usuario.get("email"))).strip(),
                "ativo": bool(data.get("ativo", usuario.get("ativo", True))),
            }
            usuarios[indice] = atualizado
            write(ARQUIVO_USUARIOS, usuarios)
            return jsonify(atualizado), 200

    return {"erro": "Usuário não encontrado"}, 404


@app.delete("/usuarios/<int:id>")
def delete_usuario(id: int):
    usuarios = read(ARQUIVO_USUARIOS)
    filtrados = [u for u in usuarios if int(u.get("id", -1)) != id]

    if len(filtrados) == len(usuarios):
        return {"erro": "Usuário não encontrado"}, 404

    write(ARQUIVO_USUARIOS, filtrados)
    return {"mensagem": "Usuário removido com sucesso"}, 200


def main(arg=[]):
    app.run(debug=True)


if __name__ == "__main__":
    main()