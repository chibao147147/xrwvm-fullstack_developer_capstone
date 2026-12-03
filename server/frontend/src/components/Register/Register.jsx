import React, { useState } from "react";
import "./Register.css";
import user_icon from "../assets/person.png";
import email_icon from "../assets/email.png";
import password_icon from "../assets/password.png";
import close_icon from "../assets/close.png";

const Register = () => {
  const [userName, setUserName] = useState("");
  const [password, setPassword] = useState("");
  const [email, setEmail] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setlastName] = useState("");
  const gohome = () => { window.location.href = window.location.origin; };
  const register = async (e) => {
    e.preventDefault();
    const res = await fetch(window.location.origin + "/djangoapp/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userName, password, firstName, lastName, email }),
    });
    const json = await res.json();
    if (json.status) {
      sessionStorage.setItem("username", json.userName);
      window.location.href = window.location.origin;
    } else if (json.error === "Already Registered") {
      alert("The user with same username is already registered");
      window.location.href = window.location.origin;
    }
  };
  return (
    <div className="register_container" style={{ width: "50%" }}>
      <div className="header" style={{ display: "flex", justifyContent: "space-between" }}>
        <span className="text">SignUp</span>
        <a href="/" onClick={gohome}><img src={close_icon} alt="X" style={{ width: "1cm" }} /></a>
      </div><hr />
      <form onSubmit={register}>
        <div className="inputs">
          <div className="input"><img src={user_icon} className="img_icon" alt="U" />
            <input type="text" name="username" placeholder="Username" className="input_field" onChange={(e) => setUserName(e.target.value)} required /></div>
          <div className="input"><img src={user_icon} className="img_icon" alt="F" />
            <input type="text" name="first_name" placeholder="First Name" className="input_field" onChange={(e) => setFirstName(e.target.value)} required /></div>
          <div className="input"><img src={user_icon} className="img_icon" alt="L" />
            <input type="text" name="last_name" placeholder="Last Name" className="input_field" onChange={(e) => setlastName(e.target.value)} required /></div>
          <div className="input"><img src={email_icon} className="img_icon" alt="E" />
            <input type="email" name="email" placeholder="Email" className="input_field" onChange={(e) => setEmail(e.target.value)} required /></div>
          <div className="input"><img src={password_icon} className="img_icon" alt="P" />
            <input type="password" name="psw" placeholder="Password" className="input_field" onChange={(e) => setPassword(e.target.value)} required /></div>
        </div>
        <div className="submit_panel"><input className="submit" type="submit" value="Register" /></div>
      </form>
    </div>
  );
};
export default Register;
