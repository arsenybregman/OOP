package com.example.egeapp

import com.chaquo.python.PyObject
import com.chaquo.python.Python

class BridgeUser(pythonInstance: PyObject) {

    private val pyObj = pythonInstance

    fun callPythonMethod(): String {
        return pyObj.callAttr("python_method").toString()
    }

    fun newKotlinMethod(): String {
        return "This method is written in Kotlin!"
    }

    fun combinedLogic(): String {
        val pythonResult = callPythonMethod()
        val kotlinResult = newKotlinMethod()
        return "$pythonResult \n $kotlinResult"
    }
}

fun createUser(value: String): BridgeUser {
    val py = Python.getInstance()
    val pyClass = py.getModule("classes/User").callAttr("User", value)
    return BridgeUser(pyClass)
}