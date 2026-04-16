function login(){
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("http://127.0.0.1:5000/login",{
        method:"POST",
        headers:{
            "Content-type" : "application/json"
        },
        body : JSON.stringify({
            "username":username,
            "password" : password
        })
    })
    .then(response =>response.json())
    .then(data => {
    console.log(data)
        if(data.success){
            window.location.href="home.html"
        }
        else{
            document.getElementById("error-msg").innerText=data.message
        }

    })

}