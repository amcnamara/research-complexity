import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/- Exact nonnegative products for Boolean tables of two population counts.
   The label convention and sum and product operations follow tp-shift/Blocks.lean. -/
namespace JointCount
noncomputable section

variable {I J : Type} {n r m : ℕ}

def Width (M : I → J → ℝ) (r : ℕ) : Prop :=
  ∃ (T : Type) (_ : Fintype T), Fintype.card T = r ∧
    ∃ (u : T → I → ℝ) (v : T → J → ℝ),
    (∀ t x, 0 ≤ u t x) ∧ (∀ t y, 0 ≤ v t y) ∧
    ∀ x y, M x y = ∑ t, u t x * v t y

variable {M N : I → J → ℝ}

theorem Width.add (h : Width M n) (g : Width N r) :
    Width (fun x y => M x y + N x y) (n+r) := by
  obtain ⟨T, ht, et, u, v, hu, hv, he⟩ := h
  obtain ⟨U, hs, es, p, q, hp, hq, hf⟩ := g
  refine ⟨T ⊕ U, inferInstance, by rw [Fintype.card_sum, et, es],
    Sum.elim u p, Sum.elim v q, ?_, ?_, ?_⟩
  · rintro (t | t) x
    exacts [hu t x, hp t x]
  · rintro (t | t) y
    exacts [hv t y, hq t y]
  · intro x y
    dsimp only
    rw [he, hf, Fintype.sum_sum_type]
    rfl

theorem Width.pull {U V : Type} (h : Width M n) (f : U → I) (g : V → J) :
    Width (fun x y => M (f x) (g y)) n := by
  obtain ⟨T, ht, et, u, v, hu, hv, he⟩ := h
  exact ⟨T, ht, et, fun t x => u t (f x), fun t y => v t (g y),
    fun t x => hu t (f x), fun t y => hv t (g y), fun x y => he (f x) (g y)⟩

theorem Width.transpose (h : Width M n) : Width (fun y x => M x y) n := by
  obtain ⟨T, ht, et, u, v, hu, hv, he⟩ := h
  exact ⟨T, ht, et, v, u, hv, hu, fun y x => by
    dsimp only; rw [he]; exact Finset.sum_congr rfl (fun _ _ => mul_comm _ _)⟩

theorem Width.byRow {A : Type} [Fintype A] [DecidableEq A]
    (a : I → A) (v : A → J → ℝ) (h : ∀ t y, 0 ≤ v t y) :
    Width (fun x y => v (a x) y) (Fintype.card A) := by
  exact ⟨A, inferInstance, rfl, fun t x => if a x = t then 1 else 0, v,
    fun t x => by dsimp only; split <;> norm_num, h, fun x y => by simp [ite_mul]⟩

def two (M : I → J → ℝ) (x : I × I) (y : J × J) := M x.1 y.1 * M x.2 y.2

theorem Width.square (h : Width M n) : Width (two M) (n^2) := by
  obtain ⟨T, ht, et, u, v, hu, hv, he⟩ := h
  refine ⟨T × T, inferInstance, by rw [Fintype.card_prod, et, sq],
    fun t x => u t.1 x.1 * u t.2 x.2, fun t y => v t.1 y.1 * v t.2 y.2,
    fun t x => mul_nonneg (hu _ _) (hu _ _), fun t y => mul_nonneg (hv _ _) (hv _ _), ?_⟩
  intro x y
  dsimp only [two]
  rw [he, he, Fintype.sum_prod_type, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro t _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro s _
  ring

def Covers {A : Type} [DecidableEq A] (P : A → A → ℝ) (e : ℝ) :=
  ∀ a c, (if a = c then 0 else e) ≤ P a c

/-- Each price uses just one count of the opposite word via the paid label. -/
theorem corner {A B : Type} [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]
    (F : A → B → Bool) (i : I → A) (j : I → B) (k : J → A) (l : J → B)
    (yes : ∀ x, F (i x) (j x) = true) (no : ∀ y, F (k y) (l y) = false)
    {P : A → A → ℝ} {Q : B → B → ℝ} {e : ℝ}
    (he : 0 ≤ e) (hp : Covers P e) (hq : Covers Q e) :
    Width (fun x y => P (i x) (k y) + Q (j x) (l y) - e)
      (Fintype.card A + Fintype.card B) := by
  let v (a : A) (y : J) := P a (k y) - if F a (l y) then e else 0
  let u (b : B) (x : I) := Q (j x) b - if F (i x) b then 0 else e
  have hv : ∀ a y, 0 ≤ v a y := by
    intro a y
    apply sub_nonneg.mpr
    apply le_trans _ (hp a (k y))
    by_cases h : a = k y
    · simp [h, no]
    · rw [if_neg h]
      split <;> simp [he]
  have hu : ∀ b x, 0 ≤ u b x := by
    intro b x
    apply sub_nonneg.mpr
    apply le_trans _ (hq (j x) b)
    by_cases h : j x = b
    · simp [← h, yes]
    · rw [if_neg h]
      split <;> simp [he]
  convert (Width.byRow i v hv).add (Width.byRow l u hu).transpose using 1
  funext x y
  dsimp only [v, u]
  split <;> ring

abbrev Word (m : ℕ) := Fin m → Bool
abbrev Count (m : ℕ) := Fin (m+1)

def wt (x : Word m) : ℕ := ∑ h, (x h).toNat

lemma wt_le (x : Word m) : wt x ≤ m := by
  calc
    wt x ≤ ∑ _ : Fin m, 1 := Finset.sum_le_sum (fun h _ => by cases x h <;> decide)
    _ = m := by simp

def count (x : Word m) : Count m := ⟨wt x, Nat.lt_succ_of_le (wt_le x)⟩
def disagree (b c : Bool) : ℝ := if b = c then 0 else 1
def ham (x y : Word m) : ℝ := ∑ h, disagree (x h) (y h)
def margin (x : Word m) (h : Fin m) : ℝ := if x h then (m:ℝ) - wt x else wt x

lemma margin_nonneg (x : Word m) (h : Fin m) : 0 ≤ margin x h := by
  unfold margin
  split
  · exact sub_nonneg.mpr (by exact_mod_cast wt_le x)
  · positivity

abbrev Tag := Bool × Bool

def left (x : Word m) (h : Fin m) (t : Tag) : ℝ :=
  if x h = t.1 then (if t.2 then margin x h else 1) else 0

def right (y : Word m) (h : Fin m) (t : Tag) : ℝ :=
  if y h = !t.1 then (if t.2 then 1 else margin y h) else 0

lemma entry (x y : Word m) (h : Fin m) :
    ∑ t : Tag, left x h t * right y h t =
      (m:ℝ)*disagree (x h) (y h) -
      ((↑(x h).toNat : ℝ) - ↑(y h).toNat) * ((wt x:ℝ) - wt y) := by
  cases hx : x h <;> cases hy : y h <;>
    simp [Fintype.sum_prod_type, Fintype.sum_bool, left, right, margin, hx, hy,
      Bool.toNat, disagree] <;> ring

lemma margins (x y : Word m) :
    ∑ t : Fin m × Tag, left x t.1 t.2 * right y t.1 t.2 =
      (m:ℝ)*ham x y - ((wt x:ℝ) - wt y)^2 := by
  have hw (a : Word m) : (wt a:ℝ) = ∑ h, (↑(a h).toNat : ℝ) := by
    simp [wt]
  rw [Fintype.sum_prod_type]
  simp only [entry, Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.mul_sum]
  simp only [ham, hw, Finset.sum_sub_distrib]
  ring

def quadratic (a c : Count m) : ℝ := ((a.val:ℝ) - c.val)^2 / m

theorem half (hm : 0 < m) :
    Width (fun (x y : Word m) => ham x y - quadratic (count x) (count y)) (4*m) := by
  have hm' : (0:ℝ) < m := by exact_mod_cast hm
  refine ⟨Fin m × Tag, inferInstance, by simp [Tag]; ring,
    fun t x => left x t.1 t.2 / m, fun t y => right y t.1 t.2, ?_, ?_, ?_⟩
  · intro t x
    apply div_nonneg _ hm'.le
    unfold left
    split
    · split
      · exact margin_nonneg _ _
      · exact zero_le_one
    · exact le_rfl
  · intro t y
    dsimp only [right]
    split
    · split
      · exact zero_le_one
      · exact margin_nonneg _ _
    · exact le_rfl
  · intro x y
    simp only [div_mul_eq_mul_div, ← Finset.sum_div, margins, quadratic, count]
    field_simp
    ring

theorem payQuadratic {e : ℝ} (he : e ≤ 1/(m:ℝ)) :
    Covers (quadratic (m := m)) e := by
  intro a c
  unfold quadratic
  split
  · positivity
  · rename_i h
    apply he.trans
    apply div_le_div_of_nonneg_right _ (by positivity)
    have hne : a.val ≠ c.val := fun h' => h (Fin.ext h')
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have h1 : (a.val:ℝ) + 1 ≤ c.val := by exact_mod_cast hlt
      nlinarith
    · have h1 : (c.val:ℝ) + 1 ≤ a.val := by exact_mod_cast hgt
      nlinarith

abbrev Input (m : ℕ) := Word m × Word m
abbrev Table (m : ℕ) := Count m → Count m → Bool

def value (F : Table m) (x : Input m) : Bool := F (count x.1) (count x.2)
def shifted (x : I → Input m) (y : J → Input m) (e : ℝ) (a : I) (c : J) : ℝ :=
  ham (x a).1 (y c).1 + ham (x a).2 (y c).2 - e

variable {F : Table m} {x : I → Input m} {y : J → Input m} {e : ℝ}

theorem both (yes : ∀ a, value F (x a) = true) (no : ∀ c, value F (y c) = false)
    (he : 0 ≤ e) {P : Count m → Count m → ℝ} (cover : Covers P e)
    (paid : Width (fun (a c : Word m) => ham a c - P (count a) (count c)) n) :
    Width (shifted x y e) (n+n+((m+1)+(m+1))) := by
  have w := corner F (fun a => count (x a).1) (fun a => count (x a).2)
    (fun c => count (y c).1) (fun c => count (y c).2) yes no he cover cover
  simp only [Count, Fintype.card_fin] at w
  have a := paid.pull (fun a => (x a).1) (fun c => (y c).1)
  have b := paid.pull (fun a => (x a).2) (fun c => (y c).2)
  convert (a.add b).add w using 1
  funext a c
  unfold shifted
  ring

theorem smallShift (hm : 0 < m)
    (yes : ∀ a, value F (x a) = true) (no : ∀ c, value F (y c) = false)
    (he : 0 ≤ e) (hle : e ≤ 1/(m:ℝ)) :
    Width (shifted x y e) (5*(2*m)+2) := by
  rw [show 5*(2*m)+2 = 4*m+4*m+((m+1)+(m+1)) by omega]
  exact both yes no he (payQuadratic hle) (half hm)

/-- All words on both sides of the given predicate, with no width hypotheses. -/
abbrev Side (F : Table m) (b : Bool) := {z : Input m // value F z = b}

def cut (F : Table m) (e : ℝ) : Side F true → Side F false → ℝ :=
  shifted (m := m) Subtype.val Subtype.val e

theorem cutSquare (hm : 0 < m) (F : Table m) (he : 0 < e) (hle : e ≤ 1/(m:ℝ)) :
    Width (two (cut F e)) ((5*(2*m)+2)^2) := by
  exact (smallShift (F := F) (x := fun z : Side F true => z.val)
    (y := fun z : Side F false => z.val) hm (fun z => z.property)
    (fun z => z.property) he.le hle).square

/-- A separate reduction for the interval through the unit shift. -/
def mismatch (a c : Count m) : ℝ := if a = c then 0 else 1

theorem throughUnit (F : Table m) (he : 0 < e) (hle : e ≤ 1)
    (paid : Width (fun (a c : Word m) => ham a c - mismatch (count a) (count c)) n) :
    Width (two (cut F e)) ((n+n+((m+1)+(m+1)))^2) := by
  have h : Covers (mismatch (m := m)) e := by
    intro a c
    unfold mismatch
    split <;> simp [hle]
  exact (both (F := F) (x := fun z : Side F true => z.val)
    (y := fun z : Side F false => z.val) (fun z => z.property)
    (fun z => z.property) he.le h paid).square

#print axioms JointCount.corner
#print axioms JointCount.half
#print axioms JointCount.smallShift
#print axioms JointCount.cutSquare
#print axioms JointCount.throughUnit

end
end JointCount
