import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

/-!
Local identities for free placement. Real homogeneous expressions are
specified on prices, and the final lemma works on vectors of slopes.
The geometric passage to exposed faces is in the accompanying note.
-/

namespace FreePatch
noncomputable section

def Lit (u : ℝ) (b : Bool) (s : ℝ) : Prop :=
  if b then 2*u ≤ s else s ≤ -(2*u)

def entry (b : Bool) (w : ℝ) : ℝ := if b then w else 0

def mask (v s : ℝ) := max (v+s) 0 - max s 0

variable {u a b c v s t : ℝ} {i j : Bool}

theorem litNeg (h : Lit u i a) : Lit u (!i) (-a) := by
  cases i <;> simp [Lit] at * <;> linarith

theorem litMin (h : Lit u i a) (k : Lit u j b) : Lit u (i && j) (min a b) := by
  cases i <;> cases j <;> simp [Lit, min_le_iff, le_min_iff] at * <;> tauto

theorem litMax (h : Lit u i a) (k : Lit u j b) : Lit u (i || j) (max a b) := by
  cases i <;> cases j <;> simp [Lit, max_le_iff, le_max_iff] at * <;> tauto

-- a,b,c are the scaled z+t,z,z-t. The only extra use of the
-- change indicator is to select a competitor on the first letter.
theorem address {l k r : Bool} (hu : 0 < u) (ab : b ≤ a) (bc : c ≤ b)
    (ha : Lit u l a) (hb : Lit u k b) (hc : Lit u r c) :
    Lit u (r || (l && !k)) (max c (min a (-b))) ∧
    Lit u (k != (r || (l && !k))) (min a (-c)) := by
  refine ⟨litMax hc (litMin ha (litNeg hb)), ?_⟩
  have key := litMin ha (litNeg hc)
  cases l <;> cases k <;> cases r <;> first
    | exact key
    | simp [Lit] at ha hb hc; linarith

theorem choose (hu : 0 < u) (hv : -(2*u) < v ∧ v < 2*u) (hs : Lit u i s) :
    mask v s = entry i v := by
  cases i <;> simp [Lit, mask, entry] at hs ⊢
  · rw [max_eq_right (by linarith : v+s ≤ 0), max_eq_right (by linarith : s ≤ 0)]
    simp
  · rw [max_eq_left (by linarith : 0 ≤ v+s), max_eq_left (by linarith : 0 ≤ s)]
    linarith

-- The same decoded address supplies the sign and location of the witness.
theorem competitor (x₁ y₁ x₂ : Bool) (r₁ r₂ ρ w₁ w₂ : ℝ) (hu : 0 < u)
    (h₁ : Lit u x₁ r₁) (h₂ : Lit u x₂ r₂) (hρ : Lit u (x₁ != y₁) ρ)
    (b₁ : |w₁| < 2*u) (b₂ : |w₂| < 2*u) :
    mask w₁ (min (-ρ) (-r₁)) + mask w₂ (min ρ (-r₂)) =
      if x₁ != y₁ then entry (!x₂) w₂ else entry (!x₁) w₁ := by
  rw [choose hu (abs_lt.mp b₁) (litMin (litNeg hρ) (litNeg h₁)),
    choose hu (abs_lt.mp b₂) (litMin hρ (litNeg h₂))]
  cases x₁ <;> cases y₁ <;> simp [entry]

-- Offsets separate the actual letter forms without changing the signs.
theorem letter (x y : Bool) (H j : ℝ) (hj : 0 < j) (hH : 4*j ≤ H) :
    let z := (4*(if x then 1 else 0) + 2*(if y then 1 else 0) - 3)*H+j
    let t := 2*H
    let sep := min |z+t| (min |z| |z-t|)
    3*H/4 ≤ sep ∧ (x = false → y = true → sep ≤ H) ∧ |z| < 4*H ∧
    (0 < z ↔ x = true) ∧
    (0 < max (z-t) (min (z+t) (-z)) ↔ y = true) := by
  cases x <;> cases y <;> simp only [Bool.false_eq_true, ↓reduceIte, le_min_iff,
    min_le_iff, abs_lt, le_abs, abs_le, lt_max_iff, lt_min_iff]
  all_goals
    simp only [Bool.true_eq_false, false_implies, implies_true, true_implies,
      true_and, iff_true, iff_false, not_lt, not_or, not_and_or]
    repeat' apply And.intro
  all_goals
    first
    | linarith
    | left; constructor <;> linarith
    | right; left; constructor <;> linarith
    | right; constructor <;> linarith
    | left; linarith
    | right; linarith

def delta (v s t : ℝ) := mask v (min (-s) t) - mask v (min s (-t))

theorem jump (hu : 0 < u) (hv : -(2*u) < v ∧ v < 2*u)
    (hs : Lit u i s) (ht : Lit u j t) :
    delta v s t = entry j v - entry i v := by
  unfold delta
  rw [choose hu hv (litMin (litNeg hs) ht), choose hu hv (litMin hs (litNeg ht))]
  cases i <;> cases j <;> simp [entry]

-- Lower cap, upper cap and unclipped alternatives. Positive gamma
-- also certifies the loss margin against the supplied competitor L.
def clip (cap a b : ℝ) := max (-cap) (min (a + max b 0) cap)

theorem selection {ι : Type*} [Fintype ι] (w r z : ι → ℝ) (x y : ι → Bool)
    (a b L M u γ : ℝ)
    (hx : ∀ k, Lit u (x k) (r k)) (hy : ∀ k, Lit u (y k) (z k))
    (ha : a = ∑ k, mask (w k) (r k)) (hb : b = ∑ k, delta (w k) (r k) (z k))
    (h₀ : γ ≤ u) (hw : ∀ k, γ ≤ 2*u+w k ∧ γ ≤ 2*u-w k)
    (h₁ : γ ≤ 4*M*(L-a)-u) (h₂ : γ ≤ 4*M*(L-a-b)-u) :
    let C := 2 * max γ 0
    let X := ∑ k, entry (x k) (w k)
    let Y := ∑ k, entry (y k) (w k)
    let f := clip C a b
    f = -C ∨ f = C ∨ ((f = X ∨ f = Y) ∧
      ∀ k, |w k| < 8*M*(L-X) ∧ |w k| < 8*M*(L-Y)) := by
  intro C X Y f
  rcases le_or_gt γ 0 with h | hp
  · have hc : C = 0 := by simp [C, max_eq_right h]
    left
    unfold f clip
    rw [hc, neg_zero, max_eq_left (min_le_right _ _)]
  have hu : 0 < u := lt_of_lt_of_le hp h₀
  have bd (k : ι) : -(2*u) < w k ∧ w k < 2*u := by
    obtain ⟨hl, hr⟩ := hw k
    constructor <;> linarith
  have ax : a = X := ha.trans (Finset.sum_congr rfl fun k _ => choose hu (bd k) (hx k))
  have byx : b = Y-X := by
    unfold Y X
    rw [← Finset.sum_sub_distrib]
    exact hb.trans (Finset.sum_congr rfl fun k _ => jump hu (bd k) (hx k) (hy k))
  rcases le_total (min (a + max b 0) C) (-C) with h | h
  · exact Or.inl (max_eq_left h)
  right
  have hmin : f = min (a + max b 0) C := max_eq_right h
  rcases le_total C (a + max b 0) with hc | hc
  · exact Or.inl (hmin.trans (min_eq_right hc))
  refine Or.inr ⟨?_, ?_⟩
  · rw [hmin, min_eq_left hc]
    rcases le_total b 0 with hl | hl
    · left; rw [max_eq_right hl, add_zero, ax]
    · right; rw [max_eq_left hl, ax, byx]; abel
  · intro k
    have h' := abs_lt.mpr (bd k)
    rw [ax] at h₁ h₂
    rw [byx, show L-X-(Y-X) = L-Y by abel] at h₂
    constructor <;> linarith

-- x precedes y. The pivot single contributes only to y.
-- α, β include the fixed pair coordinates, S = (4n+4)H.
theorem losingTie (x y : Bool) (α β S H : ℝ) (hH : 0 < H)
    (ha : |α| ≤ S - 2*H) (hb : |β| ≤ S - 2*H) :
    let q := if x then -S else S
    let A := entry x q + α
    let p := A - (entry y q + β)
    let L := entry (!x) q
    A = p + entry y q + β ∧ L - A ≥ 2*H ∧ |p| < 3*S ∧ |A| < 2*S := by
  rw [abs_le] at ha hb
  cases x <;> cases y <;> simp [entry, abs_lt] <;> constructor
    <;> first | linarith | (repeat' apply And.intro) <;> linarith

-- At the tie all left-fold guard comparisons are strict after u.
theorem interior (M m H S A L : ℝ) (hp : 0 < M) (hs : 0 < S) (hm : m ≤ H)
    (hu : 6*S ≤ M*m) (ha : |A| < 2*S) (hl : 2*H ≤ L-A) :
    let u := M*m
    (∀ v : ℝ, |v| < 3*S → u < 2*u + v ∧ u < 2*u - v) ∧
    u < 4*M*(L-A)-u ∧ - (2*u) < A ∧ A < 2*u := by
  intro u
  have up : 0 < u := by unfold u; linarith
  have h : 2*u ≤ M*(L-A) := by
    unfold u
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left (by linarith) hp.le
  change 6*S ≤ u at hu
  rw [abs_lt] at ha
  constructor
  · intro v hv
    rw [abs_lt] at hv
    constructor <;> linarith
  · exact ⟨by linarith, by linarith, by linarith⟩

section Slopes
variable {V : Type*} [AddCommGroup V]

def negPair (x : V × V) : V × V := (x.2, x.1)
def sumPair (x y : V × V) : V × V := (x.1 + y.1, x.2 + y.2)
def takeLeft (x y : V × V) : V × V := (x.1 + y.2, x.2 + y.2)
def takeRight (x y : V × V) : V × V := (y.1 + x.2, x.2 + y.2)

-- Both clamping comparisons are strict and select the unclipped term.
def out (A H C : V × V) : V :=
  let inner := negPair (takeLeft (negPair (sumPair A H)) (negPair C))
  let pair := takeRight (negPair C) inner
  pair.1 + pair.2

theorem branches (A B C : V × V) :
    let left := out A (takeRight B (0,0)) C
    let right := out A (takeLeft B (0,0)) C
    let offset := A.2 + B.2 + C.1 + C.1
    left = A.1 - A.2 + (offset + offset) ∧
    right = A.1 - A.2 + (B.1 - B.2) + (offset + offset) ∧
    right - left = B.1 - B.2 := by
  simp only [out, negPair, takeLeft, takeRight, sumPair]
  exact ⟨by abel, by abel, by abel⟩

end Slopes

#print axioms address
#print axioms letter
#print axioms competitor
#print axioms selection
#print axioms losingTie
#print axioms interior
#print axioms branches

end
end FreePatch
