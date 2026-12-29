import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.GCD

/-! Integer scores on three distinct words. A bounded auxiliary list may
vary across inputs but has the same sum above all three words of a triple. -/
namespace TagRepair

def Balance (f : ℤ → ℤ) :=
  ∀ x y z, x + y + z = 1 → f x + f y + f z = 1

theorem affine (f : ℤ → ℤ) (h : Balance f) (x : ℤ) :
    f x = (1 - 3*f 0)*x + f 0 := by
  have step (t : ℤ) : f (t+1) = f t + (1 - 3*f 0) := by
    have := h 1 0 0 (by decide)
    have a := h t 1 (-t) (by omega)
    have b := h (t+1) 0 (-t) (by omega)
    omega
  induction x using Int.induction_on with
  | hz => simp
  | hp n ih =>
    rw [step, ih]
    ring
  | hn n ih =>
    have a := step (-↑n - 1)
    rw [sub_add_cancel, ih] at a
    rw [show f (-↑n - 1) = (1 - 3*f 0)*(-↑n) + f 0 - (1 - 3*f 0) by omega]
    ring

theorem fixed (f : ℤ → ℤ) (h : Balance f) (c : ℤ) (hc : f c = 1) :
    c = 0 ∨ c = 1 := by
  rw [affine f h c] at hc
  have eq : (3 * f 0 - 1) * (3 * c - 1) = -2 := by
    calc
      _ = 1 - 3 * ((1 - 3 * f 0) * c + f 0) := by ring
      _ = -2 := by rw [hc]; decide
  have dv : (3 * c - 1) ∣ (-2 : ℤ) := ⟨3 * f 0 - 1, by rw [← eq, mul_comm]⟩
  have bd := Int.natAbs_le_of_dvd_ne_zero dv (by decide)
  omega

def repair (s b : ℤ) := 1 - 2*s + b*(3*s - 1)

theorem single (s : ℤ) (hs : s = 0 ∨ s = 1) : repair s s = 1 := by
  rcases hs with h | h <;> subst s <;> decide

theorem triple (b : ℤ) : Balance (fun s => repair s b) := by
  intro x y z h
  change repair x b + repair y b + repair z b = 1
  unfold repair
  calc
    _ = 3 - 2*(x+y+z) + b*(3*(x+y+z) - 3) := by ring
    _ = 1 := by rw [h]; ring

-- Accepted codes are represented by their lists of signs, with distinct
-- indices for equal entries. No enumeration by the checker is intended.
def tensor (a b : List ℤ) := a.flatMap (fun x => b.map (fun y => x*y))

theorem tensor_len (a b : List ℤ) : (tensor a b).length = a.length * b.length := by
  induction a with
  | nil => simp [tensor]
  | cons x xs ih =>
    rw [tensor] at ih ⊢
    simp only [List.flatMap_cons, List.length_append, List.length_map, ih, List.length_cons]
    rw [Nat.add_mul, Nat.one_mul, Nat.add_comm]

theorem tensor_sum (a b : List ℤ) : (tensor a b).sum = a.sum * b.sum := by
  have scale (x : ℤ) (l : List ℤ) : (l.map (fun y => x*y)).sum = x*l.sum := by
    induction l with
    | nil => simp
    | cons y ys ih => simp only [List.map_cons, List.sum_cons, ih, mul_add]
  induction a with
  | nil => simp [tensor]
  | cons x xs ih =>
    rw [tensor] at ih ⊢
    simp only [List.flatMap_cons, List.sum_append, ih, List.sum_cons, scale, add_mul]

def tags (sign : ℤ) (a b : List ℤ) : List ℤ :=
  [sign, -sign, 1] ++ tensor [-1,-1] a ++ tensor [-1] b ++ tensor [1,1,1] (tensor a b)

theorem retain (sign : ℤ) (a b : List ℤ) : (tags sign a b).head? = some sign := rfl

theorem length (sign : ℤ) (a b : List ℤ) :
    (tags sign a b).length = 3 + 2*a.length + b.length + 3*a.length*b.length := by
  simp only [tags, List.length_append, tensor_len, List.length_cons, List.length_nil]
  ring

theorem sum (sign : ℤ) (a b : List ℤ) : (tags sign a b).sum = repair a.sum b.sum := by
  simp only [tags, List.sum_append, tensor_sum, List.sum_cons, List.sum_nil, repair]
  ring

#print axioms affine
#print axioms fixed
#print axioms single
#print axioms triple
#print axioms retain
#print axioms length
#print axioms sum

-- Two exact-three presentations, with separate arbitrary scores in each.
def Both (f : ℤ → ℤ → ℤ) :=
  ∀ x y u v z w, x + u + z = 1 → y + v + w = 1 → f x y + f u v + f z w = 1

theorem translate (f : ℤ → ℤ → ℤ) (h : Both f) (x y u v : ℤ) :
    f (x+u) (y+v) = f x y + f u v - f 0 0 := by
  have := h x y u v (1-(x+u)) (1-(y+v)) (by omega) (by omega)
  have := h (x+u) (y+v) 0 0 (1-(x+u)) (1-(y+v)) (by omega) (by omega)
  omega

theorem stepInt (g : ℤ → ℤ) (b : ℤ) (step : ∀ x, g (x+1) = g x + b) (x : ℤ) :
    g x = g 0 + b*x := by
  induction x using Int.induction_on with
  | hz => simp
  | hp n ih => rw [step, ih]; ring
  | hn n ih =>
    have a := step (-↑n - 1)
    rw [sub_add_cancel, ih] at a
    rw [show g (-↑n - 1) = g 0 + b * -↑n - b by omega]
    ring

theorem two_affine (f : ℤ → ℤ → ℤ) (h : Both f) (x y : ℤ) :
    f x y = f 0 0 + (f 1 0 - f 0 0)*x + (f 0 1 - f 0 0)*y := by
  have hx := stepInt (fun t => f t 0) (f 1 0 - f 0 0)
    (fun t => by simpa only [zero_add, ← add_sub_assoc] using translate f h t 0 1 0) x
  have hy := stepInt (fun t => f 0 t) (f 0 1 - f 0 0)
    (fun t => by simpa only [zero_add, ← add_sub_assoc] using translate f h 0 t 0 1) y
  have eq := translate f h x 0 0 y
  rw [add_zero, zero_add, hx, hy] at eq
  rw [eq]
  ring

theorem two_criterion (c d : ℤ) :
    (∃ f : ℤ → ℤ → ℤ, Both f ∧ f c d = 1) ↔
      (Int.gcd (3*c-1) (3*d-1) : ℤ) ∣ 2 := by
  constructor
  · rintro ⟨f, h, ok⟩
    let a := f 0 0
    let u := f 1 0 - f 0 0
    let v := f 0 1 - f 0 0
    have lin : 3*a + u + v = 1 := by
      have := h 1 0 0 1 0 0 (by decide) (by decide)
      unfold a u v
      omega
    have sing : a + u*c + v*d = 1 := (two_affine f h c d).symm.trans ok
    have iden : (3*c-1)*u + (3*d-1)*v = 2 := by
      calc
        _ = 3*(a + u*c + v*d) - (3*a + u + v) := by ring
        _ = 2 := by rw [sing, lin]; decide
    rw [← iden]
    exact dvd_add (dvd_mul_of_dvd_left Int.gcd_dvd_left u)
      (dvd_mul_of_dvd_left Int.gcd_dvd_right v)
  · rintro ⟨k, hk⟩
    let u := Int.gcdA (3*c-1) (3*d-1) * k
    let v := Int.gcdB (3*c-1) (3*d-1) * k
    have eq : (3*c-1)*u + (3*d-1)*v = 2 := by
      unfold u v
      rw [← mul_assoc, ← mul_assoc, ← add_mul, ← Int.gcd_eq_gcd_ab]
      exact hk.symm
    let a := 1-u*c-v*d
    refine ⟨fun x y => a + u*x + v*y, ?_, by unfold a; ring⟩
    intro x y t w k l h₁ h₂
    calc
      _ = 3*a + u*(x+t+k) + v*(y+w+l) := by ring
      _ = 3 - ((3*c-1)*u + (3*d-1)*v) := by rw [h₁, h₂]; unfold a; ring
      _ = 1 := by rw [eq]; decide

#print axioms two_affine
#print axioms two_criterion
end TagRepair
