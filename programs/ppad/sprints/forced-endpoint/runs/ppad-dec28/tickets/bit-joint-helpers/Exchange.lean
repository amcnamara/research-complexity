import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Localize changes of a strict weighted nearest representative.
For a binary linear space, its allowed toggles are exactly its supports. -/
namespace MaskExchange
open Finset
variable {X : Type*} [DecidableEq X]

def toggle (v : X → Bool) (S : Finset X) : X → Bool :=
  fun i => if i ∈ S then !(v i) else v i

def allowed (V : Set (X → Bool)) (S : Finset X) : Prop :=
  ∀ v ∈ V, toggle v S ∈ V

def minimal (V : Set (X → Bool)) (S : Finset X) : Prop :=
  allowed V S ∧ S.Nonempty ∧ ∀ T ⊆ S, allowed V T → T.Nonempty → T = S

theorem through {V : Set (X → Bool)} {D : Finset X} (ok : allowed V D)
    {p : X} (hp : p ∈ D) : ∃ S ⊆ D, p ∈ S ∧ minimal V S := by
  classical
  let f := D.powerset.filter (fun S => p ∈ S ∧ allowed V S)
  have mem : D ∈ f := mem_filter.mpr ⟨mem_powerset.mpr (Subset.refl _), hp, ok⟩
  obtain ⟨S, hs, least⟩ := exists_min_image f Finset.card ⟨D,mem⟩
  obtain ⟨sub, hps, good⟩ := mem_filter.mp hs
  have sd := mem_powerset.mp sub
  refine ⟨S, sd, hps, good, ⟨p,hps⟩, ?_⟩
  intro T ts can hn
  by_cases ht : p ∈ T
  · exact eq_of_subset_of_card_le ts (least T (mem_filter.mpr
      ⟨mem_powerset.mpr (ts.trans sd), ht, can⟩))
  · have rest : allowed V (S \ T) := by
      intro v hv
      have eq : toggle v (S \ T) = toggle (toggle v S) T := by
        funext x
        by_cases h : x ∈ T
        · simp [toggle, h, ts h]
        · simp [toggle, h]
      rw [eq]
      exact can _ (good _ hv)
    have ss : S \ T ⊆ S := sdiff_subset
    have lb := least (S \ T) (mem_filter.mpr
      ⟨mem_powerset.mpr (ss.trans sd), mem_sdiff.mpr ⟨hps,ht⟩, rest⟩)
    have eq := eq_of_subset_of_card_le ss lb
    obtain ⟨x,hx⟩ := hn
    have hx' : x ∈ S \ T := by rw [eq]; exact ts hx
    exact False.elim ((mem_sdiff.mp hx').2 hx)

variable [Fintype X]

def diff (a b : X → Bool) : Finset X := univ.filter (fun i => a i ≠ b i)

noncomputable def cost (weight : X → ℝ) (a b : X → Bool) : ℝ :=
  ∑ i, if a i = b i then 0 else weight i

def winner (V : Set (X → Bool)) (weight : X → ℝ) (a u : X → Bool) : Prop :=
  u ∈ V ∧ ∀ v ∈ V, v ≠ u → cost weight a u < cost weight a v

omit [Fintype X] in
lemma toggle_ne (a : X → Bool) {S : Finset X} (hn : S.Nonempty) : toggle a S ≠ a := by
  obtain ⟨p,hp⟩ := hn
  intro h
  have he := congrFun h p
  cases f : a p <;> simp [toggle,hp,f] at he

theorem localize {V : Set (X → Bool)} (weight : X → ℝ)
    {a b u v : X → Bool} (hu : winner V weight a u) (hv : winner V weight b v)
    (ok : allowed V (diff u v)) {p : X} (hp : u p ≠ v p) :
    ∃ S ⊆ diff u v, p ∈ S ∧ minimal V S ∧ ∃ i ∈ S, a i ≠ b i := by
  obtain ⟨S, hs, hps, good⟩ := through ok (mem_filter.mpr ⟨mem_univ _,hp⟩)
  refine ⟨S,hs,hps,good,?_⟩
  by_contra fail
  push_neg at fail
  have wu := hu.2 _ (good.1 _ hu.1) (toggle_ne u good.2.1)
  have wv := hv.2 _ (good.1 _ hv.1) (toggle_ne v good.2.1)
  have eq : cost weight a u + cost weight b v =
      cost weight a (toggle u S) + cost weight b (toggle v S) := by
    unfold cost
    rw [← sum_add_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    by_cases h : i ∈ S
    · have ne := (mem_filter.mp (hs h)).2
      rw [fail i h]
      cases h1 : u i <;> cases h2 : v i <;> simp [toggle,h,h1,h2,add_comm] at ne ⊢
    · simp [toggle,h]
  exact (ne_of_lt (add_lt_add wu wv)) eq

#print axioms through
#print axioms localize
end MaskExchange

namespace MixedCost
open Finset
variable {I : Type*} [DecidableEq I]

noncomputable def mixed (s : Finset I) (f : Finset I → ℝ) :=
  ∑ t ∈ s.powerset, (-1:ℝ)^t.card * f t

theorem changes {s : Finset I} {f : Finset I → ℝ} (hn : mixed s f ≠ 0)
    (i : I) (hi : i ∈ s) : ∃ t ∈ (s.erase i).powerset, f t ≠ f (insert i t) := by
  by_contra fail
  push_neg at fail
  apply hn
  unfold mixed
  rw [← insert_erase hi, sum_powerset_insert (not_mem_erase _ _), ← sum_add_distrib]
  refine sum_eq_zero fun t ht => ?_
  have ht' := not_mem_mono (mem_powerset.mp ht) (not_mem_erase i s)
  rw [card_insert_of_not_mem ht', pow_succ, ← fail t ht]
  simp

theorem charge (s : Finset I) (f : Finset I → ℝ) (rate : I → ℝ)
    (bound : ∀ t ∈ s.powerset, |f t| ≤ 1)
    (pos : ∀ i ∈ s, 0 ≤ rate i)
    (edge : ∀ i ∈ s, ∀ t ∈ (s.erase i).powerset, f t ≠ f (insert i t) → 1 ≤ rate i) :
    |mixed s f| ≤ 2^s.card * ∏ i ∈ s, rate i := by
  by_cases h : mixed s f = 0
  · rw [h, abs_zero]
    exact mul_nonneg (by positivity) (prod_nonneg pos)
  have one : 1 ≤ ∏ i ∈ s, rate i := by
    refine (show 1 = ∏ _i ∈ s, (1 : ℝ) by simp).le.trans (prod_le_prod (fun _ _ => zero_le_one) ?_)
    intro i hi
    obtain ⟨t,ht,he⟩ := changes h i hi
    exact edge i hi t ht he
  calc
    _ ≤ ∑ t ∈ s.powerset, |(-1:ℝ)^t.card * f t| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _t ∈ s.powerset, (1:ℝ) := by
      refine sum_le_sum fun t ht => ?_
      rw [abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
      exact bound t ht
    _ = 2^s.card := by simp
    _ ≤ _ := le_mul_of_one_le_right (by positivity) one

#print axioms changes
#print axioms charge
end MixedCost
