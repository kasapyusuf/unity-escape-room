using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class CountDown : MonoBehaviour
{
    [SerializeField] private float timeValue = 181f;
    [SerializeField] private AudioClip clockClip, bellClip;
    public TextMeshProUGUI timeText;

    private AudioSource source;
    private bool clockPlayed, bellPlayed, finished;

    private void Awake()
    {
        source = GetComponent<AudioSource>();
    }

    private void Update()
    {
        if (finished) return;

        timeValue = Mathf.Max(0f, timeValue - Time.deltaTime);
        int remaining = Mathf.FloorToInt(timeValue);
        if (timeText != null)
            timeText.text = $"{remaining / 60:00}:{remaining % 60:00}";

        if (timeValue <= 0f)
        {
            EndGame();
            return;
        }

        if (timeValue < 1f && !bellPlayed)
        {
            bellPlayed = true;
            if (source != null && bellClip != null) source.PlayOneShot(bellClip);
        }
        else if (timeValue >= 1f && timeValue <= 11f && !clockPlayed)
        {
            clockPlayed = true;
            if (source != null && clockClip != null) source.PlayOneShot(clockClip);
        }
    }

    // The safe and the timer must not request two scene changes in one frame.
    public bool TryFinish()
    {
        if (finished) return false;
        finished = true;
        return true;
    }

    public void EndGame()
    {
        if (!TryFinish()) return;
        Cursor.lockState = CursorLockMode.None;
        Cursor.visible = true;
        SceneManager.LoadScene("Start");
    }
}
