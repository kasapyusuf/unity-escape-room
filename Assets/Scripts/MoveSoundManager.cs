using StarterAssets;
using UnityEngine;

public class MoveSoundManager : MonoBehaviour
{
    [SerializeField] private AudioSource footstepsSound, sprintSound, jumpStartSound;
    public GameObject panelb;
    public GameObject panelc;
    public GameObject paneld;
    public GameObject kasa;
    public GameObject Keys;
    public GameObject Keys1;
    public GameObject Keys2;

    private bool isGrounded = true;
    private bool waitForRelease;
    private FirstPersonController movement;
    private StarterAssetsInputs inputs;

    private void Awake()
    {
        movement = GetComponent<FirstPersonController>();
        inputs = GetComponent<StarterAssetsInputs>();
    }

    private void Update()
    {
        bool moving = inputs != null ? inputs.move.sqrMagnitude > 0.01f :
            Input.GetKey(KeyCode.W) || Input.GetKey(KeyCode.A) ||
            Input.GetKey(KeyCode.S) || Input.GetKey(KeyCode.D);

        if (Input.GetKeyDown(KeyCode.Escape))
        {
            HideClues();
            if (kasa != null && kasa.activeSelf) SetSafeOpen(false);
            // A held movement key can keep generating hits after closing a panel.
            waitForRelease = true;
        }
        else if (!moving) waitForRelease = false;

        bool walking = moving && isGrounded && (kasa == null || !kasa.activeSelf);
        bool sprinting = inputs != null ? inputs.sprint : Input.GetKey(KeyCode.LeftShift);
        if (footstepsSound != null) footstepsSound.enabled = walking && !sprinting;
        if (sprintSound != null) sprintSound.enabled = walking && sprinting;

        if (isGrounded && Input.GetKeyDown(KeyCode.Space) && (kasa == null || !kasa.activeSelf))
        {
            isGrounded = false;
            if (jumpStartSound != null) jumpStartSound.enabled = true;
        }
    }

    private void HideClues()
    {
        if (panelb != null) panelb.SetActive(false);
        if (panelc != null) panelc.SetActive(false);
        if (paneld != null) paneld.SetActive(false);
    }

    private void SetSafeOpen(bool open)
    {
        if (movement != null) movement.enabled = !open;
        if (inputs != null)
        {
            inputs.cursorLocked = !open;
            inputs.cursorInputForLook = !open;
            inputs.LookInput(Vector2.zero);
        }
        Cursor.lockState = open ? CursorLockMode.None : CursorLockMode.Locked;
        Cursor.visible = open;
        kasa.SetActive(open);
    }

    private void OnControllerColliderHit(ControllerColliderHit hit)
    {
        if (hit.gameObject.CompareTag("ground"))
        {
            isGrounded = true;
            if (jumpStartSound != null) jumpStartSound.enabled = false;
            return;
        }

        if (waitForRelease || Input.GetKey(KeyCode.Escape) || (kasa != null && kasa.activeSelf)) return;
        if (hit.gameObject.CompareTag("clue"))
        {
            if (panelb != null) panelb.SetActive(true);
            if (Keys != null) Keys.SetActive(true);
        }
        else if (hit.gameObject.CompareTag("clue2"))
        {
            if (panelc != null) panelc.SetActive(true);
            if (Keys1 != null) Keys1.SetActive(true);
        }
        else if (hit.gameObject.CompareTag("clue3"))
        {
            if (paneld != null) paneld.SetActive(true);
            if (Keys2 != null) Keys2.SetActive(true);
        }
        else if (hit.gameObject.CompareTag("kasa") && kasa != null)
        {
            HideClues();
            SetSafeOpen(true);
        }
    }
}
