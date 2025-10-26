import pytest



@pytest.fixture

def driver():
    # configuración para consultar a selenium web driver
    
    #permiten ejecutar los test
    
    
    
    
#comparar si el value que recibe del input es la credencial correcta al hacer click en login y tendría que redirigir a la página inventario.html
    
@pytest.fixture
def usuario(a,b):
    return {"username": input()}
    return {"password": input()}




def test_login(usuario):
#logeo de usuario con username y password
#click al boton login
#redirigir al inventario
#verificar el título de la página (pestaña)
   
    assert usuario["username"] == "standard_user" or "locked_out_user" or "problem_user" or "performance_glitch_user" or "error_user" or "visual_user"  
    assert usuario["password"] ==  "secret_sauce"
     
def test_catalogo():
#necesitás estar logeado (usuario y password)
#click al botón de login 
#veridicar el título del body del html
#comprobar si existen productos visibles en l página (class inventory_items con la funcion len())   
#verificar si hay un título, parrafo, precio y de cada item
#verificar elementos importantes de la página

assert len[inventory]
    
def test_carrito():
#necesitás estar logeado (usuario y password)
#click al botón de login 
#verificar que el botón del carrito incremente correctamente 
#llevarme a la página de carrito