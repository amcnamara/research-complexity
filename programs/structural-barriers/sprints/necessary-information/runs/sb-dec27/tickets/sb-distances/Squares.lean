import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Tactic.Ring

/-!
Two finite counts for distances.md. Columns and positions have labels.
Use Bool for entries and integer sums for the dot products.
-/
open Fintype
open scoped Classical
noncomputable section
namespace NamedDistances

variable {R C : Type} [Fintype R] [Fintype C]

theorem bucket {α β : Type} [Fintype α] [Fintype β] [Nonempty β] (f : α → β) :
    ∃ (A : Type) (_ : Fintype A) (g : A → α), Function.Injective g ∧
      (∀ i j, f (g i) = f (g j)) ∧ card α ≤ card β * card A := by
  let size := fun y => card {x // f x = y}
  obtain ⟨y, _, h⟩ := Finset.exists_max_image Finset.univ size Finset.univ_nonempty
  refine ⟨{x // f x = y}, inferInstance, Subtype.val, Subtype.val_injective,
    fun i j => i.property.trans j.property.symm, ?_⟩
  calc
    card α = ∑ z, size z := by
      rw [← card_congr (Equiv.sigmaFiberEquiv f), card_sigma]
    _ ≤ ∑ _z : β, size y := Finset.sum_le_sum h
    _ = _ := by simp [size]

def weight (x : R → Bool) : Fin (card R + 1) :=
  ⟨∑ i, if x i then 1 else 0, Nat.lt_succ_of_le (by
    simpa only [smul_eq_mul, Nat.mul_one, Finset.card_univ] using
      (Finset.sum_le_card_nsmul Finset.univ (fun i => if x i then 1 else 0) (1 : ℕ)
      (fun i _ => by dsimp; split <;> simp)))⟩

def sign : Bool → ℤ := fun a => if a then -1 else 1

@[simp] theorem sign_neg (x : Bool) : sign (!x) = -sign x := by cases x <;> decide

def mass (x : R → Bool) : ℤ := ∑ i, sign (x i)
def dot (x y : R → Bool) : ℤ := ∑ i, sign (x i) * sign (y i)

theorem mass_eq (x : R → Bool) : mass x = (card R : ℤ) - 2 * (weight x).val := by
  calc
    mass x = ∑ i, (1 - 2 * (↑(if x i then 1 else 0 : ℕ) : ℤ)) := by
      apply Finset.sum_congr rfl
      intro i _
      cases x i <;> decide
    _ = _ := by
      rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
      simp [weight]

theorem dot_eq (x y : R → Bool) : dot x y = mass (fun i => xor (x i) (y i)) := by
  apply Finset.sum_congr rfl
  intro i _
  dsimp
  cases x i <;> cases y i <;> decide

theorem dot_comm (x y : R → Bool) : dot x y = dot y x := by
  apply Finset.sum_congr rfl
  exact fun _ _ => mul_comm _ _

abbrev Frame (R C : Type) [Fintype R] :=
  {M : C → R → Bool // ∀ i j, i ≠ j → dot (M i) (M j) = 0}

abbrev Pair (R C : Type) [Fintype R] := Frame R C × Frame R C

def cross (p : Pair R C) : C → C → Fin (card R + 1) :=
  fun i j => weight (fun a => xor (p.1.val i a) (p.2.val j a))

def join (p q : Pair R C) : C ⊕ C → R ⊕ R → Bool
  | .inl i => Sum.elim (p.1.val i) (q.1.val i)
  | .inr i => Sum.elim (p.2.val i) (fun a => !(q.2.val i a))

omit [Fintype C] in
theorem join_ok (p q : Pair R C) (h : cross p = cross q) :
    ∀ i j, i ≠ j → dot (join p q i) (join p q j) = 0 := by
  have middle (i j : C) :
      dot (join p q (.inl i)) (join p q (.inr j)) = 0 := by
    have key : dot (p.1.val i) (p.2.val j) = dot (q.1.val i) (q.2.val j) := by
      rw [dot_eq, dot_eq, mass_eq, mass_eq]
      exact congrArg (fun t : Fin (card R + 1) => (card R : ℤ) - 2 * (t.val : ℤ))
        (congrFun (congrFun h i) j)
    simp only [dot, Fintype.sum_sum_type, join, Sum.elim_inl, Sum.elim_inr, sign_neg,
      mul_neg, Finset.sum_neg_distrib]
    exact (congrArg (fun t => t + -dot (q.1.val i) (q.2.val j)) key).trans (add_neg_cancel _)
  rintro (i | i) (j | j) ne
  · simp only [dot, Fintype.sum_sum_type, join, Sum.elim_inl, Sum.elim_inr]
    exact (congrArg₂ (· + ·) (p.1.property i j (by simpa using ne))
      (q.1.property i j (by simpa using ne))).trans (add_zero _)
  · exact middle i j
  · rw [dot_comm]
    exact middle j i
  · simp only [dot, Fintype.sum_sum_type, join, Sum.elim_inl, Sum.elim_inr, sign_neg,
      neg_mul_neg]
    exact (congrArg₂ (· + ·) (p.2.property i j (by simpa using ne))
      (q.2.property i j (by simpa using ne))).trans (add_zero _)

omit [Fintype C] in
theorem join_inj (p q p' q' : Pair R C) (h : join p q = join p' q') :
    p = p' ∧ q = q' := by
  constructor
  · apply Prod.ext <;> apply Subtype.ext <;> funext i a
    · exact congrFun (congrFun h (.inl i)) (.inl a)
    · exact congrFun (congrFun h (.inr i)) (.inl a)
  · apply Prod.ext <;> apply Subtype.ext <;> funext i a
    · exact congrFun (congrFun h (.inl i)) (.inr a)
    · exact Bool.not_inj (congrFun (congrFun h (.inr i)) (.inr a))

set_option maxHeartbeats 1000000 in
/-- Equation (2), with no division or rounding. -/
theorem doubling (R C : Type) [Fintype R] [Fintype C] :
    card (Frame R C) ^ 4 ≤
    (card R + 1) ^ (2 * card C ^ 2) * card (Frame (R ⊕ R) (C ⊕ C)) := by
  obtain ⟨A, fA, g, hg, key, hy⟩ := bucket (cross (R := R) (C := C))
  letI := fA
  let f : A × A → Frame (R ⊕ R) (C ⊕ C) :=
    fun t => ⟨join (g t.1) (g t.2), join_ok _ _ (key _ _)⟩
  have inj : Function.Injective f := by
    intro x z h
    obtain ⟨h1, h2⟩ := join_inj (g x.1) (g x.2) (g z.1) (g z.2) (congrArg Subtype.val h)
    exact Prod.ext (hg h1) (hg h2)
  have small := card_le_of_injective f inj
  rw [card_prod] at small
  have budget : card (Frame R C) ^ 2 ≤ (card R + 1) ^ (card C ^ 2) * card A := by
    simpa only [Pair, card_prod, card_fun, card_fin, ← pow_mul, pow_two] using hy
  calc
    _ = (card (Frame R C) ^ 2) ^ 2 := by rw [← pow_mul]
    _ ≤ _ := Nat.pow_le_pow_left budget 2
    _ = (card R + 1) ^ (2 * card C ^ 2) * (card A * card A) := by
      rw [mul_pow, ← pow_mul, Nat.mul_comm (card C ^ 2), pow_two (card A)]
    _ ≤ _ := Nat.mul_le_mul_left _ small

abbrev Tile (R C : Type) [Fintype R] := Frame (R × R) C

def balanced (x : Tile R C) : Prop := ∀ j i,
    mass (fun a => x.val j (i, a)) = 0 ∧ mass (fun a => x.val j (a, i)) = 0

abbrev Squares (R C : Type) [Fintype R] := {x : Tile R C // balanced x}

def lines (x : Tile R C) : C → R → Fin (card R + 1) × Fin (card R + 1) :=
  fun j i => (weight (fun a => x.val j (i, a)), weight (fun a => x.val j (a, i)))

def glue (a b c d : Tile R C) (j : C) : (R ⊕ R) × (R ⊕ R) → Bool
  | (.inl i, .inl k) => a.val j (i, k)
  | (.inl i, .inr k) => !(b.val j (i, k))
  | (.inr i, .inl k) => !(c.val j (i, k))
  | (.inr i, .inr k) => d.val j (i, k)

omit [Fintype C] in
theorem glue_ok (a b c d : Tile R C) (j l : C) (ne : j ≠ l) :
    dot (glue a b c d j) (glue a b c d l) = 0 := by
  have ha := a.property j l ne
  have hb := b.property j l ne
  have hc := c.property j l ne
  have hd := d.property j l ne
  simp only [dot, Fintype.sum_prod_type] at ha hb hc hd
  simp only [dot, Fintype.sum_prod_type, Fintype.sum_sum_type, glue, sign_neg,
    neg_mul_neg, Finset.sum_add_distrib, ha, hb, hc, hd, add_zero]

def joined (a b c d : Tile R C) : Tile (R ⊕ R) C :=
  ⟨glue a b c d, glue_ok a b c d⟩

omit [Fintype C] in
theorem margins (p q : Tile R C) (key : lines p = lines q) (j : C) (i : R) :
    mass (fun k => p.val j (i, k)) = mass (fun k => q.val j (i, k)) ∧
    mass (fun k => p.val j (k, i)) = mass (fun k => q.val j (k, i)) := by
  have e := congrFun (congrFun key j) i
  constructor
  · rw [mass_eq, mass_eq]
    exact congrArg (fun t => (card R : ℤ) - 2 * ((t : Fin (card R + 1)).val : ℤ))
      (congrArg Prod.fst e)
  · rw [mass_eq, mass_eq]
    exact congrArg (fun t => (card R : ℤ) - 2 * ((t : Fin (card R + 1)).val : ℤ))
      (congrArg Prod.snd e)

omit [Fintype C] in
theorem balance_glue (a b c d : Tile R C)
    (ab : lines a = lines b) (cd : lines c = lines d)
    (ac : lines a = lines c) (bd : lines b = lines d) :
    balanced (joined a b c d) := by
  rintro j (i | i)
  · have u := (margins _ _ ab j i).1
    have v := (margins _ _ ac j i).2
    simp only [mass] at u v
    simp only [mass, joined, Fintype.sum_sum_type, glue, sign_neg, Finset.sum_neg_distrib,
      u, v, add_neg_cancel, and_self]
  · have u := (margins _ _ cd j i).1
    have v := (margins _ _ bd j i).2
    simp only [mass] at u v
    simp only [mass, joined, Fintype.sum_sum_type, glue, sign_neg, Finset.sum_neg_distrib,
      u, v, neg_add_cancel, and_self]

omit [Fintype C] in
theorem glue_inj (a b c d e f g h : Tile R C) (eq : glue a b c d = glue e f g h) :
    a = e ∧ b = f ∧ c = g ∧ d = h := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> apply Subtype.ext <;> funext j t <;> rcases t with ⟨i, k⟩
  · exact congrFun (congrFun eq j) (.inl i, .inl k)
  · exact Bool.not_inj (congrFun (congrFun eq j) (.inl i, .inr k))
  · exact Bool.not_inj (congrFun (congrFun eq j) (.inr i, .inl k))
  · exact congrFun (congrFun eq j) (.inr i, .inr k)

set_option maxHeartbeats 1000000 in
/-- The line-sum grouping and four-quadrant assembly before (1). -/
theorem frequency_count (R C : Type) [Fintype R] [Fintype C] :
    card (Tile R C) ^ 4 ≤
    (card R + 1) ^ (8 * card R * card C) * card (Squares (R ⊕ R) C) := by
  obtain ⟨A, fA, g, hg, key, hy⟩ := bucket (lines (R := R) (C := C))
  letI := fA
  let f : (A × A) × (A × A) → Squares (R ⊕ R) C :=
    fun t => ⟨joined (g t.1.1) (g t.1.2) (g t.2.1) (g t.2.2),
      balance_glue _ _ _ _ (key _ _) (key _ _) (key _ _) (key _ _)⟩
  have inj : Function.Injective f := by
    rintro ⟨⟨i,j⟩,k,l⟩ ⟨⟨m,n⟩,p,q⟩ h
    obtain ⟨h1, h2, h3, h4⟩ := glue_inj (g i) (g j) (g k) (g l) (g m) (g n) (g p) (g q)
      (congrArg Subtype.val (congrArg Subtype.val h))
    exact Prod.ext (Prod.ext (hg h1) (hg h2)) (Prod.ext (hg h3) (hg h4))
  have small : card A ^ 4 ≤ card (Squares (R ⊕ R) C) := by
    have h := card_le_of_injective f inj
    rw [card_prod, card_prod] at h
    exact (show card A ^ 4 = card A * card A * (card A * card A) by ring).le.trans h
  have budget : card (Tile R C) ≤ (card R + 1) ^ (2 * card R * card C) * card A := by
    simpa only [card_fun, card_prod, card_fin, ← pow_two, ← pow_mul] using hy
  calc
    _ ≤ _ := Nat.pow_le_pow_left budget 4
    _ = (card R + 1) ^ (8 * card R * card C) * card A ^ 4 := by
      rw [mul_pow, ← pow_mul, show 2 * card R * card C * 4 = 8 * card R * card C by ring]
    _ ≤ _ := Nat.mul_le_mul_left _ small

end NamedDistances
end

#print axioms NamedDistances.doubling
#print axioms NamedDistances.frequency_count
