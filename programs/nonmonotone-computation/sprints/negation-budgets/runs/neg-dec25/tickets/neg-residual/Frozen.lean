import Std.Tactic

/-! Endpoints of faces under a monotone first signal.
In the cube, R is the coordinatewise order and wt the Hamming weight.
The proofs only use the order and weight facts stated here. -/
namespace Frozen

variable {α : Type} (R : α → α → Prop) (wt : α → Nat) (n b : Nat)

def Blocks (f g : α → Prop) : Prop :=
  ∀ x y, R x y → wt x + b ≤ wt y → ¬f x → f y → ¬g x ∧ g y

def Separates (f g : α → Prop) : Prop :=
  (∀ y, b ≤ wt y → f y → g y) ∧ (∀ x, wt x + b ≤ n → ¬f x → ¬g x)

theorem endpoints (f g : α → Prop) (bot top : α)
    (low : ∀ x, R bot x) (high : ∀ x, R x top)
    (botw : wt bot = 0) (topw : wt top = n)
    (bounded : ∀ x, wt x ≤ n) (zero : ¬f bot) (one : f top) :
    Blocks R wt b f g ↔ Separates wt n b f g := by
  constructor
  · intro h
    constructor
    · intro y hy fy
      exact (h bot y (low y) (by omega) zero fy).2
    · intro x hx fx
      exact (h x top (high x) (by omega) fx one).1
  · rintro ⟨hp, hn⟩ x y _ hxy fx fy
    have := bounded y
    exact ⟨hn x (by omega) fx, hp y (by omega) fy⟩

def Band (f g : α → Prop) : Prop :=
  ∀ x, b ≤ wt x → wt x + b ≤ n → (g x ↔ f x)

theorem necessary (f g : α → Prop) (sep : Separates wt n b f g) :
    Band wt n b f g := by
  intro x xl xh
  exact ⟨fun gx => Classical.byContradiction (fun fx => sep.2 x xh fx gx), sep.1 x xl⟩

def clip (h : α → Prop) (x : α) := b ≤ wt x ∧ (n < wt x + b ∨ h x)

theorem sufficient (f h : α → Prop) (ok : Band wt n b f h)
    (hw : ∀ x y, R x y → wt x ≤ wt y) (hm : ∀ x y, R x y → h x → h y) :
    Separates wt n b f (clip wt n b h) ∧
    (∀ x y, R x y → clip wt n b h x → clip wt n b h y) := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · intro y hy fy
    refine ⟨hy, ?_⟩
    by_cases e : wt y + b ≤ n
    · exact Or.inr ((ok y hy e).mpr fy)
    · exact Or.inl (by omega)
  · rintro x hx fx ⟨hx',hi|hh⟩
    · omega
    · exact fx ((ok x hx' hx).mp hh)
  · rintro x y hxy ⟨hx, h'⟩
    have := hw x y hxy
    refine ⟨by omega, ?_⟩
    rcases h' with hi|hh
    · exact Or.inl (by omega)
    · exact Or.inr (hm x y hxy hh)

/-- Each bin has width at most floor(n/k) in weight difference.
The transcript is the index of the bin, with k available codes. -/
def bin (n k w : Nat) := w / (n / k + 1)

theorem fits (k w : Nat) (hk : 0 < k) (hw : w ≤ n) : bin n k w < k := by
  unfold bin
  apply (Nat.div_lt_iff_lt_mul (Nat.succ_pos _ : 0 < n / k + 1)).mpr
  have := Nat.div_add_mod n k
  have := Nat.mod_lt n hk
  rw [Nat.mul_succ]
  omega

theorem capacity (k x y : Nat) (same : bin n k x = bin n k y) :
    y ≤ x + n / k := by
  unfold bin at same
  let d := n / k + 1
  have hx := Nat.div_add_mod x d
  have hy := Nat.div_add_mod y d
  have hm := Nat.mod_lt y (Nat.succ_pos _ : 0 < d)
  change x / d = y / d at same
  rw [same] at hx
  change y % d < d at hm
  omega

#print axioms endpoints
#print axioms necessary
#print axioms sufficient
#print axioms fits
#print axioms capacity
end Frozen
