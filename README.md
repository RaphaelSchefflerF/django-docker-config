# django-docker-config

Sistema de upload de arquivos com Django + Gunicorn + Nginx + PostgreSQL usando Docker Compose.

## 🚀 Características

- ✅ Upload de arquivos com interface moderna
- ✅ Armazenamento persistente de arquivos
- ✅ Interface responsiva e elegante
- ✅ PostgreSQL como banco de dados
- ✅ Nginx como reverse proxy
- ✅ Docker Compose para orquestração

## 📋 Pré-requisitos

- Docker
- Docker Compose

## 🛠️ Como executar

### 1. Clone o repositório
```bash
git clone <seu-repositorio>
cd django-docker-config
```

### 2. Subir os containers
```bash
docker compose up -d --build
```

### 3. Acessar a aplicação
- **Interface principal**: http://localhost/
- **Lista de arquivos**: http://localhost/files/

## 📁 Estrutura do projeto

```
django-docker-config/
├── app/                    # Código Django
│   ├── mysite/            # Configurações Django
│   ├── templates/         # Templates HTML
│   └── static/           # Arquivos CSS/JS
├── docker-compose.yml    # Orquestração dos containers
├── Dockerfile           # Imagem do Django
├── nginx.conf          # Configuração Nginx
├── requirements.txt    # Dependências Python
└── .env               # Variáveis de ambiente
```

## 🌐 Rotas disponíveis

- `/` - Formulário de upload de arquivos
- `/files/` - Lista de arquivos enviados
- `/media/<arquivo>` - Acesso direto aos arquivos

## 💾 Armazenamento

Os uploads ficam armazenados no volume Docker `uploads_data` e são servidos pela rota `/media/`.

## 🔧 Configuração

As variáveis de ambiente estão definidas no arquivo `.env`:

- `POSTGRES_DB` - Nome do banco de dados
- `POSTGRES_USER` - Usuário do PostgreSQL
- `POSTGRES_PASSWORD` - Senha do PostgreSQL
- `POSTGRES_HOST` - Host do banco (padrão: db)
- `POSTGRES_PORT` - Porta do banco (padrão: 5432)

## 📝 Logs

Para visualizar os logs:

```bash
# Todos os serviços
docker compose logs -f

# Apenas Django
docker compose logs -f web

# Apenas Nginx
docker compose logs -f nginx

# Apenas PostgreSQL
docker compose logs -f db
```

## 🛑 Parar os serviços

```bash
docker compose down
```

## 🗑️ Remover volumes (apagar dados)

```bash
docker compose down -v
```
