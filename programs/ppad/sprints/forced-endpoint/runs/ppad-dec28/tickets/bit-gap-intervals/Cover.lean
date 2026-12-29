import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.ZMod.Basic

/- Scaled binomial certificates on both sides of the one-third margin.
   The fixed population scaling step is also used in bit-gap-degree/Fixed.lean. -/
namespace Intervals

abbrev F := ZMod 2

def C (x i : ℕ) : F := (x.choose i : F)

lemma halve (x i : ℕ) : C x (i*2) = C (x/2) i := by
  have h := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := x) (k := i*2) (p := 2)
  unfold C
  rw [(ZMod.natCast_eq_natCast_iff _ _ _).mpr h,
    Nat.mul_mod_left, Nat.mul_div_cancel _ (by decide : 0 < 2)]
  simp

theorem scale (b x i : ℕ) : C x (i*2^b) = C (x/2^b) i := by
  induction b generalizing x with
  | zero => simp
  | succ b ih =>
    rw [pow_succ, ← Nat.mul_assoc, halve, ih, Nat.div_div_eq_div_mul, Nat.mul_comm 2]


abbrev Triple := ℕ × ℕ × ℕ

def five : List Triple :=
  [(0,0,6), (0,1,3), (0,1,5), (0,2,3), (0,2,4), (0,4,0), (0,4,1), (2,0,3), (2,1,1), (2,2,1), (4,0,1)]

def six : List Triple :=
  [(0,0,6), (0,2,2), (0,2,3), (0,2,4), (0,2,5), (0,4,0), (0,4,1), (1,2,2), (1,2,3), (2,0,1), (2,0,5), (2,1,3), (4,0,1)]

def order (i : Triple) := i.1 + i.2.1 + i.2.2

theorem costs :
    (∀ i ∈ five, order i ≤ 6) ∧ (∀ i ∈ six, order i ≤ 7) := by
  decide

def eval (h x y w : ℕ) : List Triple → F
  | [] => 0
  | (i,j,k) :: tail => C x (i*h) * C y (j*h) * C w (k*h) + eval h x y w tail

theorem reduce (p x y w : ℕ) (L : List Triple) :
    eval (2^p) x y w L = eval 1 (x/2^p) (y/2^p) (w/2^p) L := by
  induction L with
  | nil => rfl
  | cons entry tail ih =>
    obtain ⟨i,j,k⟩ := entry
    simp only [eval, scale, Nat.mul_one, ih]

def test (L : List Triple) (n u v s : ℕ) : Prop :=
  ∀ x y z : Fin n, x.val + y.val < n → z.val ≤ x.val →
    x.val + y.val ≤ 3*z.val+2 → y.val ≤ 2*x.val+1 →
    eval 1 (u+x.val) (v+y.val) (s+z.val) L = 1 ∧
    eval 1 (u+y.val) (v+x.val) (s-1-z.val) L = 0

set_option maxRecDepth 6000
set_option maxHeartbeats 2000000

theorem small : test five 5 6 6 5 := by
  unfold test
  decide

theorem large : test six 6 0 4 7 := by
  unfold test
  decide

lemma floor_bounds {h : ℕ} (pos : 0 < h) (x : ℕ) :
    (x/h)*h ≤ x ∧ x < (x/h)*h + h := by
  exact ⟨Nat.div_mul_le_self x h, by
    rw [← Nat.succ_mul, ← Nat.div_lt_iff_lt_mul pos]
    exact Nat.lt_succ_self _⟩

lemma quotient {h : ℕ} (pos : 0 < h) (x a : ℕ)
    (lo : a*h ≤ x) (hi : x < a*h+h) : x/h = a := by
  have h1 := (Nat.le_div_iff_mul_le pos).mpr lo
  rw [← Nat.succ_mul] at hi
  have h2 := (Nat.div_lt_iff_lt_mul pos).mpr hi
  omega

lemma move {h : ℕ} (pos : 0 < h) (u x : ℕ) :
    (u*h+x)/h = u+x/h := by
  obtain ⟨lo,hi⟩ := floor_bounds pos x
  apply quotient pos <;> rw [Nat.add_mul] <;> omega

lemma reverse {h : ℕ} (pos : 0 < h) (s r : ℕ) (bound : r < s*h) :
    (s*h-1-r)/h = s-1-r/h := by
  obtain ⟨lo,hi⟩ := floor_bounds pos r
  have := (Nat.div_lt_iff_lt_mul pos).mpr bound
  have e : (s-1-r/h)*h + h + (r/h)*h = s*h := by
    rw [← Nat.succ_mul, ← Nat.add_mul, show (s-1-r/h).succ + r/h = s by omega]
  apply quotient pos <;> omega

lemma rounded {x y r n h : ℕ} (pos : 0 < h)
    (cap : x+y < n*h) (side : r < x) (gap : x+y ≤ 3*r+2) :
    x/h + y/h < n ∧ r/h ≤ x/h ∧ x/h + y/h ≤ 3*(r/h)+2 ∧ y/h ≤ 2*(x/h)+1 := by
  obtain ⟨xl,xu⟩ := floor_bounds pos x
  obtain ⟨yl,_⟩ := floor_bounds pos y
  obtain ⟨rl,ru⟩ := floor_bounds pos r
  refine ⟨?_, Nat.div_le_div_right (by omega), ?_, ?_⟩
  · by_contra! e
    have := Nat.mul_le_mul_right h e
    rw [Nat.add_mul] at this
    omega
  · by_contra! e
    have := Nat.mul_le_mul_right h (show 3*(r/h)+3 ≤ x/h+y/h by omega)
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc] at this
    omega
  · by_contra! e
    have := Nat.mul_le_mul_right h (show 2*(x/h)+2 ≤ y/h by omega)
    rw [Nat.add_mul, Nat.mul_assoc] at this
    omega

/-- x counts the positives on the winning side, y on the other.
    r is the winning signed count minus one. The two evaluations
    correspond to the winning side being right and left respectively. -/
def valid (L : List Triple) (n u v s : ℕ) : Prop :=
  ∀ p x y r : ℕ, x+y < n*2^p → r < x → x+y ≤ 3*r+2 →
    eval (2^p) (u*2^p+x) (v*2^p+y) (s*2^p+r) L = 1 ∧
    eval (2^p) (u*2^p+y) (v*2^p+x) (s*2^p-1-r) L = 0

theorem lift {L : List Triple} {n u v s : ℕ} (ok : test L n u v s) (hs : n ≤ s) :
    valid L n u v s := by
  intro p x y r cap side gap
  have pos : 0 < 2^p := Nat.two_pow_pos _
  obtain ⟨e, f, g, j⟩ := rounded pos cap side gap
  have hs' := Nat.mul_le_mul_right (2^p) hs
  rw [reduce, reduce, move pos, move pos, move pos, move pos, move pos, reverse pos _ _ (by omega)]
  have hx := (Nat.le_add_right _ _).trans_lt e
  have hy := (Nat.le_add_left _ _).trans_lt e
  exact ok ⟨x/2^p,hx⟩ ⟨y/2^p,hy⟩ ⟨r/2^p,f.trans_lt hx⟩ e f g j

theorem cover : valid five 5 6 6 5 ∧ valid six 6 0 4 7 :=
  ⟨lift small (by decide), lift large (by decide)⟩

#print axioms rounded
#print axioms cover
#print axioms scale
#print axioms costs
#print axioms reduce
#print axioms small
#print axioms large
end Intervals
