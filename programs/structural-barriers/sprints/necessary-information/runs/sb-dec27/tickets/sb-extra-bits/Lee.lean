import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Minimum Lee weight for the ternary incidence powers modulo a power of two.
The arbitrary integer function q chooses representatives independently. -/
namespace TernaryLee

def Words : ℕ → Type
| 0 => Unit
| n+1 => Fin 3 × Words n

abbrev F (n : ℕ) := Words n → ℤ

def T : (n : ℕ) → F n → F n
| 0, f => f
| n+1, f => fun (i,y) => T n (fun x =>
    if i = 0 then f (1,x) + f (2,x)
    else if i = 1 then f (0,x) + f (2,x) else f (0,x) + f (1,x)) y

def mass : (n : ℕ) → F n → ℤ
| 0, f => |f ()|
| n+1, f => mass n (fun x => f (0,x)) + mass n (fun x => f (1,x))
           + mass n (fun x => f (2,x))

theorem linear (n : ℕ) (f g : F n) (y : Words n) :
    T n (fun x => f x + g x) y = T n f y + T n g y := by
  induction n with
  | zero => rfl
  | succ n ih =>
    obtain ⟨i,y⟩ := y
    rw [T, T, T, ← ih]
    dsimp only
    congr 2
    funext x
    split_ifs <;> ring

theorem double (n : ℕ) (f : F n) :
    mass n (fun x => 2*f x) = 2*mass n f := by
  induction n with
  | zero =>
    simp only [mass]
    by_cases h : 0 ≤ f ()
    · rw [abs_of_nonneg h, abs_of_nonneg (by omega)]
    rw [abs_of_nonpos (show f () ≤ 0 by omega), abs_of_nonpos (by omega)]
    ring
  | succ n ih =>
    simp only [mass, ih]
    ring

theorem nn (n : ℕ) (f : F n) : 0 ≤ mass n f := by
  induction n with
  | zero => exact abs_nonneg _
  | succ n ih => exact add_nonneg (add_nonneg (ih _) (ih _)) (ih _)

def cost (n r : ℕ) (g q : F n) := mass n (fun x => g x - 2^r * q x)
def divides (n r : ℕ) (g : F n) := ∀ x, (2:ℤ)^r ∣ g x
def Low (n : ℕ) := ∀ (r : ℕ) (f q : F n), cost n r (T n f) q < 2^n → divides n r (T n f)

/-- If only one slice survives then its weight can be divided by two,
simultaneously reducing the exponent of the modulus. -/
theorem third {n r : ℕ} (ih : Low n) (a b c f q : F n)
    (eq : ∀ x, a x = b x + c x - 2*T n f x)
    (hb : divides n r b) (hc : divides n r c)
    (h : cost n r a q < 2 * 2^n) : divides n r a := by
  cases r with
  | zero => intro x; simp
  | succ r =>
    unfold divides at hb hc
    choose u hu using hb
    choose v hv using hc
    let z : F n := fun x => u x + v x - q x
    have e : (fun x => a x - (2:ℤ)^(r+1)*q x) =
        (fun x => 2*((2:ℤ)^r*z x - T n f x)) := by
      funext x
      rw [eq, hu, hv]
      dsimp [z]
      ring
    unfold cost at h
    rw [e, double] at h
    have neg (g : F n) : mass n (fun x => -g x) = mass n g := by
      clear * - n g
      induction n with
      | zero => simp [mass]
      | succ n ind => simp only [mass, ind]
    have small : cost n r (T n f) z < 2^n := by
      unfold cost
      rw [← neg]
      simp only [neg_sub]
      linarith
    intro x
    obtain ⟨p,hp⟩ := ih r f z small x
    refine ⟨u x + v x - p, ?_⟩
    rw [eq, hu, hv, hp]
    ring

theorem bound (n : ℕ) : Low n := by
  induction n with
  | zero =>
    intro r f q h x
    change |f () - 2^r * q ()| < (2:ℤ)^0 at h
    have h' := abs_lt.mp h
    change Unit at x
    cases x
    refine ⟨q (), ?_⟩
    change f () = _
    norm_num at h'
    omega
  | succ n ih =>
    intro r f q h
    let a : F n := fun x => f (0,x)
    let b : F n := fun x => f (1,x)
    let c : F n := fun x => f (2,x)
    let A := T n (fun x => b x + c x)
    let B := T n (fun x => a x + c x)
    let C := T n (fun x => a x + b x)
    let u : F n := fun x => q (0,x)
    let v : F n := fun x => q (1,x)
    let w : F n := fun x => q (2,x)
    have score : cost n r A u + cost n r B v + cost n r C w < 2 * 2^n := by
      rw [mul_comm, ← pow_succ]
      simpa only [cost, mass, T, ↓reduceIte, one_ne_zero, show (2:Fin 3) ≠ 0 by decide,
        show (2:Fin 3) ≠ 1 by decide] using h
    have na : 0 ≤ cost n r A u := nn n _
    have nb : 0 ≤ cost n r B v := nn n _
    have nc : 0 ≤ cost n r C w := nn n _
    have da : divides n r A := by
      by_cases ha : cost n r A u < 2^n
      · exact ih r _ u ha
      · apply third ih A B C a u _ (ih r _ v (by change cost n r B v < _; omega))
          (ih r _ w (by change cost n r C w < _; omega)) (by omega)
        intro x
        simp only [A, B, C, linear]
        ring
    have db : divides n r B := by
      by_cases hb : cost n r B v < 2^n
      · exact ih r _ v hb
      · apply third ih B A C b v _ da (ih r _ w (by change cost n r C w < _; omega)) (by omega)
        intro x
        simp only [A, B, C, linear]
        ring
    have dc : divides n r C := by
      apply third ih C A B c w _ da db (by omega)
      intro x
      simp only [A, B, C, linear]
      ring
    rintro ⟨i,y⟩
    rw [T]
    by_cases i0 : i = 0
    · simpa only [i0, if_true] using da y
    by_cases i1 : i = 1
    · simpa only [i0, i1, one_ne_zero, if_true, if_false] using db y
    simpa only [i0, i1, if_false] using dc y

#print axioms bound
end TernaryLee
