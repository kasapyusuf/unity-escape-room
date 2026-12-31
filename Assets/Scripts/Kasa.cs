using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

public class Kasa : MonoBehaviour
{
    public string dogruSifre = "139";
    public InputField sifreGirdisi;
    public Canvas kasaAcildiPaneli;

    private CountDown countdown;
    private bool solved;

    private void OnEnable()
    {
        countdown = FindObjectOfType<CountDown>();
        if (sifreGirdisi == null) sifreGirdisi = GetComponent<InputField>();
        if (sifreGirdisi == null || sifreGirdisi.textComponent == null) return;

        // Room's decorative child covers the input and its placeholder.
        Transform overlay = transform.Find("Panel");
        if (overlay != null) overlay.gameObject.SetActive(false);

        sifreGirdisi.interactable = true;
        sifreGirdisi.contentType = InputField.ContentType.Pin;
        sifreGirdisi.textComponent.fontSize = 32;
        sifreGirdisi.textComponent.alignment = TextAnchor.MiddleCenter;
        Prompt("3 digits + Enter");
    }

    private void Prompt(string message)
    {
        sifreGirdisi.text = string.Empty;
        if (sifreGirdisi.placeholder is Text label)
        {
            label.alignment = TextAnchor.MiddleCenter;
            label.fontSize = 28;
            label.text = message;
        }
        sifreGirdisi.Select();
        sifreGirdisi.ActivateInputField();
    }

    private void LateUpdate()
    {
        // Read the completed legacy UI input after EventSystem.Update.
        if (Input.GetKeyDown(KeyCode.Return) || Input.GetKeyDown(KeyCode.KeypadEnter))
            SifreKontrolEt();
    }

    public void SifreKontrolEt()
    {
        if (!isActiveAndEnabled || solved || sifreGirdisi == null || sifreGirdisi.textComponent == null) return;
        if (string.IsNullOrEmpty(dogruSifre) || sifreGirdisi.text != dogruSifre)
        {
            Prompt("Try again + Enter");
            return;
        }

        if (countdown != null && !countdown.TryFinish()) return;
        solved = true;
        if (kasaAcildiPaneli != null) kasaAcildiPaneli.gameObject.SetActive(true);
        Cursor.lockState = CursorLockMode.None;
        Cursor.visible = true;
        SceneManager.LoadScene("GameOver");
    }
}
