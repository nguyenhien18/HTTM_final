"""Start a local educational demo. Read README.md before deployment."""
import os
import uvicorn
if __name__=='__main__':
    print('DiaLearn MAS: http://127.0.0.1:8000 | graph =',os.getenv('GRAPH_BACKEND','sqlite'))
    uvicorn.run('app.main:app',host='127.0.0.1',port=8000)
