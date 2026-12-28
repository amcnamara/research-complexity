import Std

/- Recursive binary degree and its distance bound in degree.md.
   A function with sections a, b equals a + x * (a + b) over F₂. -/
namespace FieldWeight

def Cube : Nat → Type
  | 0 => Unit
  | n+1 => Bool × Cube n

def onBit {n : Nat} (f : Cube (n+1) → Bool) (b : Bool) : Cube n → Bool :=
  fun v => f (b, v)

def diff {n : Nat} (a b : Cube n → Bool) := fun v => xor (a v) (b v)

def wt : (n : Nat) → (Cube n → Bool) → Nat
  | 0, f => if f () then 1 else 0
  | n+1, f => wt n (onBit f false) + wt n (onBit f true)

def low : (n : Nat) → Nat → (Cube n → Bool) → Prop
  | 0, _, _ => True
  | n+1, d, f =>
    low n d (onBit f false) ∧
    (onBit f false = onBit f true ∨
     (0 < d ∧ low n (d-1) (diff (onBit f false) (onBit f true))))

theorem triangle (n : Nat) (f g : Cube n → Bool) :
    wt n (diff f g) ≤ wt n f + wt n g := by
  induction n with
  | zero =>
    simp only [wt, diff]
    have val (x y : Bool) :
        (if xor x y then 1 else 0) ≤ (if x then 1 else 0) + (if y then 1 else 0) := by
      cases x <;> cases y <;> decide
    exact val (f ()) (g ())
  | succ n ih =>
    simp only [wt]
    change wt n (diff (onBit f false) (onBit g false)) +
        wt n (diff (onBit f true) (onBit g true)) ≤ _
    have h := ih (onBit f false) (onBit g false)
    have h' := ih (onBit f true) (onBit g true)
    omega

theorem lowZero (n d : Nat) : low n d (fun _ => false) := by
  induction n with
  | zero => exact True.intro
  | succ n ih => exact ⟨ih, Or.inl rfl⟩

private theorem derivative {n d : Nat} (f : Cube (n+1) → Bool)
    (hf : low (n+1) d f) :
    low n (d-1) (diff (onBit f false) (onBit f true)) := by
  rcases hf.2 with e|h
  · rw [e]
    have zero : diff (onBit f true) (onBit f true) = fun _ => false := by
      funext v
      simp [diff]
    rw [zero]
    exact lowZero n _
  exact h.2

theorem lowDiff (n d : Nat) (f g : Cube n → Bool)
    (hf : low n d f) (hg : low n d g) : low n d (diff f g) := by
  induction n generalizing d with
  | zero => exact True.intro
  | succ n ih =>
    refine ⟨ih d _ _ hf.1 hg.1, ?_⟩
    by_cases h : d = 0
    · left
      have fe : onBit f false = onBit f true := hf.2.resolve_right (by omega)
      have ge : onBit g false = onBit g true := hg.2.resolve_right (by omega)
      change diff (onBit f false) (onBit g false) = diff (onBit f true) (onBit g true)
      rw [fe, ge]
    right
    refine ⟨by omega, ?_⟩
    have e : diff (onBit (diff f g) false) (onBit (diff f g) true) =
        diff (diff (onBit f false) (onBit f true)) (diff (onBit g false) (onBit g true)) := by
      funext v
      simp only [diff, onBit]
      cases f (false, v) <;> cases f (true, v) <;>
        cases g (false, v) <;> cases g (true, v) <;> decide
    rw [e]
    exact ih _ _ _ (derivative f hf) (derivative g hg)

theorem weight (n d : Nat) (f : Cube n → Bool)
    (hf : low n d f) (hit : ∃ v, f v = true) :
    2^n ≤ wt n f * 2^d := by
  induction n generalizing d with
  | zero =>
    obtain ⟨v, hv⟩ := hit
    change Unit at v
    cases v
    have h : 0 < 2^d := Nat.pow_pos (by decide)
    simpa [wt, hv] using h
  | succ n ih =>
    rw [wt, Nat.pow_succ]
    by_cases e : onBit f false = onBit f true
    · have lo : ∃ v, onBit f false v = true := by
        obtain ⟨⟨b,v⟩,hv⟩ := hit
        refine ⟨v, ?_⟩
        cases b with
        | false => exact hv
        | true =>
          rw [e]
          exact hv
      have b := ih d _ hf.1 lo
      rw [← e, Nat.add_mul]
      omega
    obtain ⟨pos, hp⟩ := hf.2.resolve_left e
    have hh : ∃ v, diff (onBit f false) (onBit f true) v = true := by
      apply Classical.byContradiction
      intro bad
      apply e
      funext v
      have hv : diff (onBit f false) (onBit f true) v ≠ true :=
        fun h => bad ⟨v,h⟩
      simp only [diff] at hv
      have equal (x y : Bool) (h : xor x y ≠ true) : x = y := by
        cases x <;> cases y <;> simp_all
      exact equal _ _ hv
    have first := ih (d-1) _ hp hh
    have second := Nat.mul_le_mul_right (2^(d-1)) (triangle n (onBit f false) (onBit f true))
    have exp : 2^d = 2^(d-1)*2 := by
      rw [← Nat.pow_succ, show (d-1).succ = d by omega]
    rw [exp, ← Nat.mul_assoc]
    exact Nat.mul_le_mul_right 2 (Nat.le_trans first second)

theorem sparseEdit (n d : Nat) (f g : Cube n → Bool)
    (hf : low n d f) (hit : ∃ v, diff f g v = true)
    (radius : wt n (diff f g) * 2^d < 2^n) : ¬ low n d g := by
  intro hg
  exact Nat.not_le_of_lt radius (weight n d _ (lowDiff n d f g hf hg) hit)

#print axioms lowDiff
#print axioms weight
#print axioms sparseEdit
end FieldWeight
