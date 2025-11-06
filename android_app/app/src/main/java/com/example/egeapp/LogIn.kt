package com.example.egeapp

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import android.widget.Toast
import com.example.egeapp.R
import com.google.firebase.auth.FirebaseAuth
import com.google.firebase.auth.FirebaseUser

class LogIn : ComponentActivity() {

    private lateinit var tvRedirectSignUp: TextView
    lateinit var input_mail: EditText
    private lateinit var input_password: EditText
    lateinit var login_button: Button
    lateinit var auth: FirebaseAuth

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.login)

        login_button = findViewById<Button>(R.id.login_button)
        input_mail = findViewById<EditText>(R.id.etSEmailAddress)
        input_password = findViewById<EditText>(R.id.etSPassword)
        val tvRedirectLogin = findViewById<TextView>(R.id.tvRedirectLogin)
        auth = FirebaseAuth.getInstance()



        tvRedirectLogin.setOnClickListener {
            val intent = Intent(this, EntranceActivity::class.java)
            startActivity(intent)
            finish()
        }

        login_button.setOnClickListener {
            login()
        }
    }

    private fun login() {
        val email = input_mail.text.toString()
        val pass = input_password.text.toString()
        // calling signInWithEmailAndPassword(email, pass)
        // function using Firebase auth object
        // On successful response Display a Toast
        auth.signInWithEmailAndPassword(email, pass).addOnCompleteListener(this) {
            if (it.isSuccessful) {
                Toast.makeText(this, "Successfully LoggedIn", Toast.LENGTH_SHORT).show()
                val intent = Intent(this, MainPageActivity::class.java)
                startActivity(intent)
            } else
                Toast.makeText(this, "Log In failed ", Toast.LENGTH_SHORT).show()
        }
    }
}