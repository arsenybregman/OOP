package com.example.egeapp.database

import Tag
import Task
import TaskDatabase
import kotlinx.coroutines.flow.Flow

// TaskRepository.kt
class TaskRepository(private val taskDatabase: TaskDatabase) {

    fun getAllTasks(): Flow<List<Task>> = taskDatabase.taskDao().getAllTasks()

    fun getTasksByNumber(number: Int): Flow<List<Task>> =
        taskDatabase.taskDao().getTasksByNumber(number)

    fun getAvailableTaskNumbers(): Flow<List<Int>> =
        taskDatabase.taskDao().getAvailableTaskNumbers()

    fun getTasksByTag(tagId: Int): Flow<List<Task>> =
        taskDatabase.tagTaskDao().getTasksByTag(tagId)

    fun getAllTags(): Flow<List<Tag>> = taskDatabase.tagDao().getAllTags()

    suspend fun getTagsForTask(taskId: Int): List<Tag> =
        taskDatabase.tagTaskDao().getTagsForTask(taskId)
}