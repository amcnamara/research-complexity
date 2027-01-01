import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Cube and projection code adapted from mixtures-jan01 / om-check-lists / Lists.lean.
    The two different forbidden cross patterns extend the disjoint-pair induction
    in Kaibel and Weltge, Theorem 1. -/

namespace Crosses
open Finset
open scoped Classical
noncomputable section

/-- D lists all disjoint pairs. Hit is the forbidden single intersection. -/
structure Grid where
  X : Type
  D : Finset (X × X)
  Hit : X → X → Prop

def tag {X : Type} (i j : Bool) (p : X × X) :
    (Bool × X) × (Bool × X) := ((i,p.1), (j,p.2))

def join3 {X : Type} (a b c : Finset (X × X)) :
    Finset ((Bool × X) × (Bool × X)) :=
  (a.image (tag false false) ∪ b.image (tag true false)) ∪ c.image (tag false true)

theorem count3 {X : Type} (a b c : Finset (X × X)) :
    (join3 a b c).card = a.card + b.card + c.card := by
  have inj (i j : Bool) : Function.Injective (tag (X := X) i j) := by
    intro p q h
    exact congrArg (fun z => (z.1.2,z.2.2)) h
  have sep (i j u v : Bool) (p q : Finset (X × X)) (ne : (i,j) ≠ (u,v)) :
      Disjoint (p.image (tag i j)) (q.image (tag u v)) := by
    rw [disjoint_left]
    intro x hx hy
    obtain ⟨r, _, rfl⟩ := mem_image.mp hx
    obtain ⟨s, _, eq⟩ := mem_image.mp hy
    exact ne (congrArg (fun z => (z.1.1,z.2.1)) eq.symm)
  unfold join3
  rw [card_union_of_disjoint, card_union_of_disjoint, card_image_of_injective _ (inj _ _),
      card_image_of_injective _ (inj _ _), card_image_of_injective _ (inj _ _)]
  · exact sep _ _ _ _ _ _ (by decide)
  · rw [disjoint_union_left]
    exact ⟨sep _ _ _ _ _ _ (by decide), sep _ _ _ _ _ _ (by decide)⟩

def extend (g : Grid) : Grid where
  X := Bool × g.X
  D := join3 g.D g.D g.D
  Hit x y := if x.1 && y.1 then (x.2, y.2) ∈ g.D else g.Hit x.2 y.2

def cube : ℕ → Grid
  | 0 => ⟨Unit, {((),())}, fun _ _ => False⟩
  | n+1 => extend (cube n)

theorem total (n : ℕ) : (cube n).D.card = 3^n := by
  induction n with
  | zero => exact card_singleton _
  | succ n ih =>
    change (join3 (cube n).D (cube n).D (cube n).D).card = _
    rw [count3, ih, pow_succ]
    omega


/-- The second crossing must not have the specified type when the first hits once. -/
def Avoid (g : Grid) (hit : Bool) (S : Finset (g.X × g.X)) : Prop :=
  ∀ p ∈ S, ∀ q ∈ S, g.Hit p.1 q.2 →
    ¬ (if hit then g.Hit q.1 p.2 else (q.1,p.2) ∈ g.D)

theorem compress {X : Type} [DecidableEq X] (A B C : Finset X) :
    A.card + B.card + C.card ≤ (A ∪ B).card + (A ∪ C).card + (B ∩ C).card := by
  have h1 := card_union_add_card_inter A B
  have h2 := card_union_add_card_inter A C
  have h3 := card_union_add_card_inter (A ∩ B) (A ∩ C)
  have h4 : (A ∩ B) ∪ (A ∩ C) ⊆ A := union_subset inter_subset_left inter_subset_left
  have h5 : (A ∩ B) ∩ (A ∩ C) ⊆ B ∩ C := by
    intro x hx
    simp only [mem_inter] at *
    exact ⟨hx.1.2, hx.2.2⟩
  have := card_le_card h4
  have := card_le_card h5
  omega

theorem reduction (g : Grid) (v : Bool) (S : Finset ((Bool × g.X) × (Bool × g.X)))
    (sub : S ⊆ (extend g).D) (ok : Avoid (extend g) v S) :
    ∃ U ⊆ g.D, ∃ V ⊆ g.D, ∃ W ⊆ g.D,
      Avoid g v U ∧ Avoid g v V ∧ Avoid g false W ∧
      (v = false → W = ∅) ∧ S.card ≤ U.card + V.card + W.card := by
  let part := fun i j => g.D.filter (fun p => tag i j p ∈ S)
  let A := part false false
  let B := part true false
  let C := part false true
  have cover : S ⊆ join3 A B C := by
    intro p hp
    obtain hp' := sub hp
    change p ∈ join3 g.D g.D g.D at hp'
    rcases mem_union.mp hp' with hab | hc
    · rcases mem_union.mp hab with ha | hb
      · obtain ⟨x, hx, rfl⟩ := mem_image.mp ha
        exact mem_union_left _ (mem_union_left _
          (mem_image.mpr ⟨x, mem_filter.mpr ⟨hx, hp⟩, rfl⟩))
      · obtain ⟨x, hx, rfl⟩ := mem_image.mp hb
        exact mem_union_left _ (mem_union_right _
          (mem_image.mpr ⟨x, mem_filter.mpr ⟨hx, hp⟩, rfl⟩))
    · obtain ⟨x, hx, rfl⟩ := mem_image.mp hc
      exact mem_union_right _ (mem_image.mpr ⟨x, mem_filter.mpr ⟨hx, hp⟩, rfl⟩)
  have left (p : g.X × g.X) (hp : p ∈ A ∪ B) : ∃ i, tag i false p ∈ S := by
    rcases mem_union.mp hp with h | h
    · exact ⟨false, (mem_filter.mp h).2⟩
    · exact ⟨true, (mem_filter.mp h).2⟩
  have right (p : g.X × g.X) (hp : p ∈ A ∪ C) : ∃ j, tag false j p ∈ S := by
    rcases mem_union.mp hp with h | h
    · exact ⟨false, (mem_filter.mp h).2⟩
    · exact ⟨true, (mem_filter.mp h).2⟩

  have up (i j : Bool) (x y : g.X) (h : (x,y) ∈ g.D) (hij : (i,j) ≠ (true,true)) :
      ((i,x),(j,y)) ∈ (extend g).D := by
    change ((i,x),(j,y)) ∈ join3 g.D g.D g.D
    cases i <;> cases j
    · exact mem_union_left _ (mem_union_left _ (mem_image.mpr ⟨_, h, rfl⟩))
    · exact mem_union_right _ (mem_image.mpr ⟨_, h, rfl⟩)
    · exact mem_union_left _ (mem_union_right _ (mem_image.mpr ⟨_, h, rfl⟩))
    · exact False.elim (hij rfl)
  refine ⟨A ∪ B, union_subset (filter_subset _ _) (filter_subset _ _),
          A ∪ C, union_subset (filter_subset _ _) (filter_subset _ _),
          B ∩ C, inter_subset_left.trans (filter_subset _ _), ?_, ?_, ?_, ?_, ?_⟩
  · intro p hp q hq hh h
    obtain ⟨i, hi⟩ := left p hp
    obtain ⟨j, hj⟩ := left q hq
    apply ok _ hi _ hj
    · cases i <;> exact hh
    · cases v
      · exact up j false _ _ h (by simp)
      · cases j <;> exact h
  · intro p hp q hq hh h
    obtain ⟨i, hi⟩ := right p hp
    obtain ⟨j, hj⟩ := right q hq
    apply ok _ hi _ hj hh
    cases v
    · exact up false i _ _ h (by simp)
    · exact h
  · intro p hp q hq hh h
    have pa := (mem_filter.mp (mem_inter.mp hp).2).2
    have qb := (mem_filter.mp (mem_inter.mp hq).1).2
    cases v
    · have pb := (mem_filter.mp (mem_inter.mp hp).1).2
      exact ok _ pb _ pa (mem_filter.mp (mem_inter.mp hp).1).1
        (up false false _ _ (mem_filter.mp (mem_inter.mp hp).1).1 (by decide))
    · exact ok _ pa _ qb hh h
  · intro hv
    subst v
    ext p
    rw [iff_false_intro (Finset.not_mem_empty p), iff_false]
    intro hp
    have pb := mem_filter.mp (mem_inter.mp hp).1
    have pc := mem_filter.mp (mem_inter.mp hp).2
    exact ok _ pb.2 _ pc.2 pb.1 (up false false _ _ pb.1 (by decide))
  · have h := card_le_card cover
    rw [count3] at h
    exact h.trans (compress A B C)

theorem oneZero (n : ℕ) : ∀ S ⊆ (cube n).D, Avoid (cube n) false S → S.card ≤ 2^n := by
  induction n with
  | zero =>
    intro S sub _
    exact (card_le_card sub).trans (le_of_eq (total 0))
  | succ n ih =>
    intro S sub ok
    obtain ⟨U,u,V,v,W,_,hu,hv,_,hw,h⟩ := reduction (cube n) false S sub ok
    rw [hw rfl, card_empty] at h
    have := ih U u hu
    have := ih V v hv
    rw [pow_succ]
    omega

theorem oneOne (n : ℕ) : ∀ S ⊆ (cube n).D, Avoid (cube n) true S →
    2*S.card ≤ (n+2)*2^n := by
  induction n with
  | zero =>
    intro S sub _
    have h := card_le_card sub
    rw [total] at h
    simp at h ⊢
    exact h
  | succ n ih =>
    intro S sub ok
    obtain ⟨U,u,V,v,W,w,hu,hv,hw,_,h⟩ := reduction (cube n) true S sub ok
    have := ih U u hu
    have := ih V v hv
    have := oneZero n W w hw
    rw [pow_succ, show (n+1+2)*(2^n*2) = 2*((n+2)*2^n)+2*2^n by ring]
    omega


/-- No bound on unrestricted cells. Only ratios at disjoint entries matter. -/
theorem mass (n : ℕ) (r : (cube n).X × (cube n).X → ℝ) (δ : ℝ)
    (d : 0 ≤ δ) (cap : ∀ p ∈ (cube n).D, r p ≤ 1)
    (gap : ∀ p ∈ (cube n).D, ∀ q ∈ (cube n).D, (cube n).Hit p.1 q.2 →
      (cube n).Hit q.1 p.2 → r p * r q ≤ δ * δ) :
    2 * ∑ p ∈ (cube n).D, r p ≤ ((n : ℝ)+2)*2^n + 2*3^n*δ := by
  let T := (cube n).D.filter fun p => δ < r p
  have avoid : Avoid (cube n) true T := by
    intro p hp q hq hh hh'
    obtain ⟨u,a⟩ := mem_filter.mp hp
    obtain ⟨v,b⟩ := mem_filter.mp hq
    exact not_lt_of_ge (gap p u q v hh hh') (mul_lt_mul_of_le_of_lt_of_nonneg_of_pos a.le b d (d.trans_lt a))
  have count := oneOne n T (filter_subset _ _) avoid
  have est : ∑ p ∈ (cube n).D, r p ≤
      ∑ p ∈ (cube n).D, ((if δ < r p then (1:ℝ) else 0) + δ) := by
    apply sum_le_sum
    intro p hp
    split
    · exact (cap p hp).trans (le_add_of_nonneg_right d)
    · rename_i h
      simpa using le_of_not_gt h
  rw [sum_add_distrib, ← sum_filter, sum_const, sum_const, nsmul_eq_mul,
      nsmul_eq_mul, mul_one, total, Nat.cast_pow, Nat.cast_ofNat] at est
  have bound : 2 * (T.card : ℝ) ≤ ((n:ℝ)+2)*2^n := by exact_mod_cast count
  change ∑ p ∈ (cube n).D, r p ≤ (T.card : ℝ) + 3^n * δ at est
  linarith

theorem cover {I : Type} (s : Finset I) (n : ℕ)
    (r : I → (cube n).X × (cube n).X → ℝ) (w : I → ℝ) (δ : ℝ)
    (d : 0 ≤ δ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (cap : ∀ i ∈ s, ∀ p ∈ (cube n).D, r i p ≤ 1)
    (gap : ∀ i ∈ s, ∀ p ∈ (cube n).D, ∀ q ∈ (cube n).D, (cube n).Hit p.1 q.2 →
      (cube n).Hit q.1 p.2 → r i p * r i q ≤ δ * δ)
    (paid : ∀ p ∈ (cube n).D, 1 ≤ ∑ i ∈ s, w i * r i p) :
    2 * (3:ℝ)^n ≤ (∑ i ∈ s, w i) * (((n:ℝ)+2)*2^n + 2*3^n*δ) := by
  have h := sum_le_sum paid
  rw [sum_const, nsmul_eq_mul, total, Nat.cast_pow, Nat.cast_ofNat, mul_one,
      sum_comm] at h
  apply (mul_le_mul_of_nonneg_left h (by norm_num : (0:ℝ) ≤ 2)).trans
  rw [mul_sum, sum_mul]
  apply sum_le_sum
  intro i hi
  rw [← mul_sum, mul_left_comm]
  exact mul_le_mul_of_nonneg_left (mass n (r i) δ d (cap i hi) (gap i hi)) (hw i hi)

#print axioms mass
#print axioms cover
#print axioms total
#print axioms oneZero
#print axioms oneOne
end
end Crosses
