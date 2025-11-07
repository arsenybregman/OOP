import androidx.room.ColumnInfo
import androidx.room.Entity
import androidx.room.PrimaryKey
import androidx.room.Dao
import androidx.room.ForeignKey
import androidx.room.Query
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import kotlinx.coroutines.flow.Flow


@Entity(tableName = "tasks")
data class Task(
    @PrimaryKey val id: Int,
    val text: String,
    val number: Int,
    val answer: String,
    @ColumnInfo(name = "image_text") val imageText: String?,
    @ColumnInfo(name = "image_answer") val imageAnswer: String?
)

@Entity(tableName = "tags")
data class Tag(
    @PrimaryKey val id: Int,
    val theme: String,
    val description: String,
    val version: String
)

@Entity(
    tableName = "tag_task",
    foreignKeys = [
        ForeignKey(
            entity = Task::class,
            parentColumns = ["id"],
            childColumns = ["task_id"]
        ),
        ForeignKey(
            entity = Tag::class,
            parentColumns = ["id"],
            childColumns = ["tag_id"]
        )
    ]
)
data class TagTaskRelation(
    @PrimaryKey val id: Int,
    @ColumnInfo(name = "task_id") val taskId: Int,
    @ColumnInfo(name = "tag_id")val tagId: Int
)


// Добавим в TaskDao.kt
@Dao
interface TaskDao {
    @Query("SELECT * FROM tasks WHERE number = :taskNumber")
    fun getTasksByNumber(taskNumber: Int): Flow<List<Task>>

    @Query("SELECT * FROM tasks WHERE id = :taskId")
    suspend fun getTaskById(taskId: Int): Task?  // Изменили String на Int

    @Query("SELECT * FROM tasks")
    fun getAllTasks(): Flow<List<Task>>

    @Query("SELECT DISTINCT number FROM tasks ORDER BY number")
    fun getAvailableTaskNumbers(): Flow<List<Int>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(tasks: List<Task>)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insert(task: Task)
}

// Добавим в TagDao.kt
@Dao
interface TagDao {
    @Query("SELECT * FROM tags")
    fun getAllTags(): Flow<List<Tag>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(tags: List<Tag>)
}

// Добавим в TagTaskDao.kt
@Dao
interface TagTaskDao {
    @Query("SELECT t.* FROM tags t INNER JOIN tag_task tt ON t.id = tt.tag_id WHERE tt.task_id = :taskId")
    suspend fun getTagsForTask(taskId: Int): List<Tag>  // Изменили String на Int

    @Query("SELECT task.* FROM tasks task INNER JOIN tag_task tt ON task.id = tt.task_id WHERE tt.tag_id = :tagId")
    fun getTasksByTag(tagId: Int): Flow<List<Task>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(relations: List<TagTaskRelation>)
}