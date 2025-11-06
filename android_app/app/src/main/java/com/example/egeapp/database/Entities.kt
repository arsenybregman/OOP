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


@Dao
interface TaskDao {
    @Query("SELECT * FROM tasks WHERE number = :taskNumber")
    fun getTasksByNumber(taskNumber: Int): Flow<List<Task>>

    @Query("SELECT * FROM tasks WHERE id = :taskId")
    suspend fun getTaskById(taskId: String): Task?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(tasks: List<Task>)


}

@Dao
interface TagTaskDao {
    @Query("SELECT t.* FROM tags t INNER JOIN tag_task tt ON t.id = tt.tag_id WHERE tt.task_id = :taskId")
    suspend fun getTagsForTask(taskId: String): List<Tag>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(relations: List<TagTaskRelation>)
}