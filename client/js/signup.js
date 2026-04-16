function signup(){
    const username = document.getElementById("reg_username").value;
    const email = document.getElementById("reg_email").value;
    const phone = document.getElementById("reg_phone").value;
    const password = document.getElementById("reg_password").value;

    fetch("http://127.0.0.1:5000/signup",{
        method:"POST",
        headers:{
            "Content-type":"application/json"
        },
        body : JSON.stringify({
            "username":username,
            "email":email,
            "phone":phone,
            "password":password
        })

    })
    .then(response =>response.json())
    .then(data => {
        console.log(data);
        if(data.success){
            window.location.href="home.html"
        }
        else{
            document.getElementById("error-msg").innerText=data.message
        }
    })
    console.log("username",username)
    console.log("email",email)
    console.log("password",password)
    console.log("phone",phone)


}