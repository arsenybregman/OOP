package com.example.egeapp.database

import Task
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.catch
import kotlinx.coroutines.launch
import javax.inject.Inject
import dagger.hilt.android.lifecycle.HiltViewModel

// TaskViewModel.kt
@HiltViewModel
class TaskViewModel @Inject constructor(
    private val taskRepository: TaskRepository
) : ViewModel() {

    // LiveData для списка заданий
    private val _tasks = MutableStateFlow<List<Task>>(emptyList())
    val tasks: StateFlow<List<Task>> = _tasks.asStateFlow()

    // LiveData для доступных номеров
    private val _availableNumbers = MutableStateFlow<List<Int>>(emptyList())
    val availableNumbers: StateFlow<List<Int>> = _availableNumbers.asStateFlow()

    // LiveData для текущего выбранного номера
    private val _selectedNumber = MutableStateFlow<Int?>(null)
    val selectedNumber: StateFlow<Int?> = _selectedNumber.asStateFlow()

    // LiveData для ошибок
    private val _errorMessage = MutableStateFlow<String?>(null)
    val errorMessage: StateFlow<String?> = _errorMessage.asStateFlow()

    init {
        loadAvailableNumbers()
    }

    private fun loadAvailableNumbers() {
        viewModelScope.launch {
            taskRepository.getAvailableTaskNumbers()
                .catch { e ->
                    _errorMessage.value = "Ошибка загрузки номеров: ${e.message}"
                }
                .collect { numbers ->
                    _availableNumbers.value = numbers
                    // Автоматически выбираем первый номер, если он есть
                    if (numbers.isNotEmpty() && _selectedNumber.value == null) {
                        _selectedNumber.value = numbers.first()
                    }
                }
        }
    }

    fun selectTaskNumber(number: Int) {
        _selectedNumber.value = number
        loadTasksByNumber(number)
    }

    private fun loadTasksByNumber(number: Int) {
        viewModelScope.launch {
            taskRepository.getTasksByNumber(number)
                .catch { e ->
                    _errorMessage.value = "Ошибка загрузки заданий: ${e.message}"
                }
                .collect { tasksList ->
                    _tasks.value = tasksList
                }
        }
    }

    fun clearError() {
        _errorMessage.value = null
    }
}