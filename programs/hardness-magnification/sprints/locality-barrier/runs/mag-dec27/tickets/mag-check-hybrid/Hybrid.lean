import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.EquivFin

/-!
Finite checks for the hybrid AND/OR count. A label identifies a removed pin,
so several labels are allowed to have the same tail.
-/

namespace HybridCheck
open Finset

section Tracking
variable {E : Type*} [DecidableEq E]

/-- Split the labels into two large parts. No candidate in the laminar
family can contain a mark from each part. The family is augmented with
all singletons before applying this result. -/
theorem splitLabels (R : Finset E) (F : Finset (Finset E)) (u : ℕ)
    (pos : 0 < u) (large : 2 * u < R.card)
    (singles : ∀ x ∈ R, ({x} : Finset E) ∈ F)
    (miss : ∀ A ∈ F, A ⊆ R ∧ 2 * u ≤ (R \ A).card)
    (lam : ∀ A ∈ F, ∀ B ∈ F, A ⊆ B ∨ B ⊆ A ∨ Disjoint A B) :
    ∃ S : Finset E, S ⊆ R ∧ u ≤ S.card ∧ u ≤ (R \ S).card ∧
      ∀ B ∈ F, B ⊆ S ∨ B ⊆ R \ S := by
  classical
  let good (P : Finset E) := ∀ B ∈ F, B ⊆ P ∨ Disjoint B P
  let pool := R.powerset.filter fun P => good P ∧ P.card < u
  have ne : pool.Nonempty := by
    refine ⟨∅, mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _), ?_, by simpa⟩⟩
    exact fun _ _ => .inr (by simp)
  obtain ⟨P, hp, best⟩ := exists_max_image pool card ne
  obtain ⟨ps, ok, tiny⟩ := mem_filter.mp hp
  have pr := mem_powerset.mp ps
  obtain ⟨x, xr, xp⟩ := exists_mem_not_mem_of_card_lt_card (show P.card < R.card by omega)
  let through := F.filter (fun B => x ∈ B)
  have xn : through.Nonempty := ⟨{x}, mem_filter.mpr ⟨singles x xr, by simp⟩⟩
  obtain ⟨A, ha, top⟩ := exists_max_image through card xn
  obtain ⟨af, xa⟩ := mem_filter.mp ha
  have ar := (miss A af).1
  have cut : good (P ∪ A) := by
    intro B bf
    rcases ok B bf with bp | bp
    · exact .inl (Subset.trans bp subset_union_left)
    rcases lam B bf A af with ba | ab | apart
    · exact .inl (Subset.trans ba subset_union_right)
    · have le := top B (mem_filter.mpr ⟨bf, ab xa⟩)
      have eq := eq_of_subset_of_card_le ab le
      exact .inl (eq ▸ (show A ⊆ P ∪ A from subset_union_right))
    · exact .inr (disjoint_union_right.mpr ⟨bp, apart⟩)
  have incl : P ∪ A ⊆ R := union_subset pr ar
  have enough : u ≤ (P ∪ A).card := by
    by_contra! small
    have le := best (P ∪ A) (mem_filter.mpr ⟨mem_powerset.mpr incl, cut, small⟩)
    have lt : P.card < (P ∪ A).card :=
      card_lt_card ⟨subset_union_left, fun h => xp (h (mem_union_right P xa))⟩
    exact (not_lt_of_ge le) lt
  have other : u ≤ (R \ (P ∪ A)).card := by
    have h := (miss A af).2
    have a := card_sdiff_add_card_eq_card ar
    have b := card_sdiff_add_card_eq_card incl
    have c := card_union_le P A
    omega
  refine ⟨P ∪ A, incl, enough, other, ?_⟩
  intro B bf
  rcases cut B bf with contained | out
  · exact .inl contained
  · exact .inr (fun _ hy => mem_sdiff.mpr ⟨(miss B bf).1 hy, disjoint_left.mp out hy⟩)

#print axioms HybridCheck.splitLabels
end Tracking

section Restoration
variable {V E I : Type*}

/-- Finite paths, including length zero, on which every vertex is allowed. -/
inductive Reach (arc : V → V → Prop) (start allowed : V → Prop) : V → Prop where
  | first {x} : start x → allowed x → Reach arc start allowed x
  | step {x y} : Reach arc start allowed x → arc x y → allowed y → Reach arc start allowed y

def full (keep : V → V → Prop) (src dst : E → V) (x y : V) : Prop :=
  keep x y ∨ ∃ e, src e = x ∧ dst e = y

/-- With all outside escapes forced, a differing path avoiding a unit's
intercept implies a path in the kept graph avoiding it. Restarting at a
controller does not require that controller to have differing values. -/
theorem restore (keep : V → V → Prop) (src dst ctl : E → V)
    (start clear diff : V → Prop) (init : ∀ v, start v → clear v)
    (matchedPin : ∀ e, keep (ctl e) (dst e))
    (forced : ∀ e, Reach keep start clear (src e) → ¬start (ctl e) → ¬diff (dst e))
    {v} (path : Reach (full keep src dst) start (fun w => clear w ∧ diff w) v) :
    Reach keep start clear v := by
  induction path with
  | first hx allowed => exact .first hx allowed.1
  | step _ edge allowed ih =>
    rcases edge with wire | ⟨e, rfl, rfl⟩
    · exact .step ih wire allowed.1
    · by_cases inside : start (ctl e)
      · exact .step (.first inside (init _ inside)) (matchedPin e) allowed.1
      · exact (forced e ih inside allowed.2).elim

/-- For two actual inputs sharing answers and intercepts, each differing
vertex is clear of all intercepts. Use a lower-ranked differing predecessor
until reaching one of the selected raw sources. -/
theorem joint (keep : V → V → Prop) (src dst ctl : E → V)
    (start clear : I → V → Prop) (tap diff : V → Prop) (rank : V → ℕ)
    (init : ∀ i v, start i v → clear i v)
    (matchedPin : ∀ e, keep (ctl e) (dst e))
    (forced : ∀ i e, Reach keep (start i) (clear i) (src e) →
        ¬start i (ctl e) → ¬diff (dst e))
    (blocked : ∀ i v, tap v → ¬Reach keep (start i) (clear i) v)
    (agree : ∀ i v, diff v → clear i v)
    (back : ∀ v, diff v → (∃ i, start i v) ∨
      ∃ w, rank w < rank v ∧ full keep src dst w v ∧ diff w) :
    ∀ v, tap v → ¬diff v := by
  have trace (n : ℕ) : ∀ v, rank v = n → diff v →
      ∃ i, Reach (full keep src dst) (start i) (fun w => clear i w ∧ diff w) v := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro v eq dv
      rcases back _ dv with ⟨i, first⟩ | ⟨w, lt, wire, dw⟩
      · exact ⟨i, .first first ⟨agree i v dv, dv⟩⟩
      · obtain ⟨i, prev⟩ := ih (rank w) (lt.trans_eq eq) w rfl dw
        exact ⟨i, .step prev wire ⟨agree i v dv, dv⟩⟩
  intro v tv dv
  obtain ⟨i, path⟩ := trace _ v rfl dv
  exact blocked i v tv (restore keep src dst ctl _ _ _ (init i) matchedPin (forced i) path)

#print axioms HybridCheck.restore
#print axioms HybridCheck.joint
end Restoration

/-- Uniform sample space. Normalize the count of usable pairs into one
block by the expected number before dropping partners on their slices.
These two moment bounds suffice even if blocks are correlated. -/
theorem manyPartners {Ω : Type*} [Fintype Ω] (f : Ω → ℚ)
    (avg : 15 * (Fintype.card Ω : ℚ) ≤ 16 * ∑ x, f x)
    (sq : 16 * (∑ x, (f x)^2) ≤ 17 * (Fintype.card Ω : ℚ)) :
    5 * (Fintype.card Ω : ℚ) ≤
      8 * ∑ x, if 1 / 4 ≤ f x then (1 : ℚ) else 0 := by
  have h : (∑ x, (4 * f x - 2 * (f x)^2 - 1)) ≤
      ∑ x, if 1 / 4 ≤ f x then (1 : ℚ) else 0 := by
    apply sum_le_sum
    intro x _
    split
    · nlinarith [sq_nonneg (f x - 1)]
    · nlinarith [sq_nonneg (f x)]
  rw [sum_sub_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, sum_const,
      card_univ, nsmul_eq_mul, mul_one] at h
  linarith

/-- H indexes head assignments and also strings of intercept bits. W
indexes partner choices. Only actual answer strings in A are needed. -/
theorem cancelHeads {H W A X O : Type*} [Fintype H] [Nonempty H]
    [Fintype W] [Fintype A] (make : H × W → X) (C : X → O)
    (ans : X → A) (hit : X → H) (inj : Function.Injective (C ∘ make))
    (read : ∀ p q, hit (make p) = hit (make q) → ans (make p) = ans (make q) →
      C (make p) = C (make q)) : Fintype.card W ≤ Fintype.card A := by
  let code : H × W → H × A := fun p => (hit (make p), ans (make p))
  have uniq : Function.Injective code := by
    intro p q e
    exact inj (read p q (congrArg Prod.fst e) (congrArg Prod.snd e))
  have count := Fintype.card_le_of_injective code uniq
  rw [Fintype.card_prod, Fintype.card_prod] at count
  exact Nat.le_of_mul_le_mul_left count Fintype.card_pos

#print axioms HybridCheck.manyPartners
#print axioms HybridCheck.cancelHeads

end HybridCheck
