from pyscript import document 

def Operation(event):

    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)

    # The Formula to Compute the Average of two scores
    result = (num1 + num2) / 2

    # This code displays the result of the forumula in the HTML script
    document.getElementById("result").innerText = "The Average is:" + str (result)