import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Pairwise
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! A bound on the number of rows of a disjointness matrix from
    triangular lengths on the two families, over one supplier type. -/

namespace Fraction

open scoped Classical

variable {X Z : Type} {P : X → Z → Prop}

def Cap (P : X → Z → Prop) (A : Z → Prop) (d : ℕ) : Prop :=
  ∀ w : List (X × Z), (∀ p ∈ w, A p.2 ∧ P p.1 p.2) →
    w.Pairwise (fun p q => ¬ P p.1 q.2) → w.length ≤ d

def Meet (P : X → Z → Prop) (z w : Z) : Prop := ∃ x, P x z ∧ P x w

theorem reduce {A : Z → Prop} {d : ℕ} (h : Cap P A (d+1))
    {x : X} {z : Z} (hz : A z) (hx : P x z) :
    Cap P (fun u => A u ∧ ¬ P x u) d := by
  intro w hits above
  have le := h ((x,z) :: w) (by
    intro p hp
    rcases List.mem_cons.mp hp with rfl | hmem
    · exact ⟨hz,hx⟩
    · exact ⟨(hits p hmem).1.1, (hits p hmem).2⟩)
    (List.pairwise_cons.mpr ⟨fun p hp => (hits p hp).1.2, above⟩)
  exact Nat.le_of_succ_le_succ le

theorem empty {A : Z → Prop} (h : Cap P A 0)
    {x : X} {z : Z} (hz : A z) (hx : P x z) : False := by
  have le := h [(x,z)] (by
    intro p hp
    have eq := List.mem_singleton.mp hp
    subst p
    exact ⟨hz,hx⟩) (by simp)
  exact Nat.not_succ_le_zero 0 le

theorem hit {A : Z → Prop} {d : ℕ} (h : Cap P A d) (good : X → Prop) :
    ∃ s : Finset X, s.card ≤ d ∧ (∀ x ∈ s, good x) ∧
      ∀ z, A z → (∃ x, good x ∧ P x z) → ∃ x ∈ s, P x z := by
  induction d generalizing A with
  | zero =>
    refine ⟨∅, by simp, by simp, ?_⟩
    rintro z hz ⟨x, _, hx⟩
    exact (empty h hz hx).elim
  | succ d ih =>
    by_cases any : ∃ z, A z ∧ ∃ x, good x ∧ P x z
    · obtain ⟨z, hz, x, gx, hx⟩ := any
      obtain ⟨s, small, inside, covers⟩ := ih (reduce h hz hx)
      refine ⟨insert x s, (Finset.card_insert_le _ _).trans (Nat.succ_le_succ small), ?_, ?_⟩
      · intro y hy
        rcases Finset.mem_insert.mp hy with rfl | hmem
        · exact gx
        · exact inside _ hmem
      · intro u hu occurs
        by_cases yes : P x u
        · exact ⟨x, Finset.mem_insert_self _ _, yes⟩
        · obtain ⟨y, hy, yu⟩ := covers u ⟨hu,yes⟩ occurs
          exact ⟨y, Finset.mem_insert_of_mem hy, yu⟩
    · refine ⟨∅, by simp, by simp, ?_⟩
      exact fun z hz e => (any ⟨z,hz,e⟩).elim

def bound (a : ℕ) : ℕ → ℕ
  | 0 => 1
  | s+1 => a * bound a s + 1

theorem rowTypes {A B : Z → Prop} {a s : ℕ}
    (ha : Cap P A a) (hb : Cap P B s) :
    ∃ f : Z → Fin (bound a s), ∀ u v, A u → A v → f u = f v →
      ∀ w, B w → (Meet P u w ↔ Meet P v w) := by
  induction s generalizing B with
  | zero =>
    refine ⟨fun _ => ⟨0, by simp [bound]⟩, ?_⟩
    intro u v _ _ _ w hw
    constructor <;> rintro ⟨x, _, hx⟩ <;> exact (empty hb hw hx).elim
  | succ s ih =>
    obtain ⟨T, size, legal, cover⟩ := hit ha (fun x => ∃ w, B w ∧ P x w)
    have sub (x : ↥T) : Cap P (fun w => B w ∧ ¬ P x.val w) s := by
      obtain ⟨w, hw, hx⟩ := legal x.val x.property
      exact reduce hb hw hx
    let recode (x : ↥T) := Classical.choose (ih (sub x))
    let key (z : Z) : Option (↥T × Fin (bound a s)) :=
      if e : ∃ x : ↥T, P x.val z then
        some (e.choose, recode e.choose z)
      else none
    have enough : Fintype.card (Option (↥T × Fin (bound a s))) ≤
        Fintype.card (Fin (bound a (s+1))) := by
      rw [Fintype.card_option, Fintype.card_prod, Fintype.card_coe,
        Fintype.card_fin, Fintype.card_fin, bound]
      exact Nat.succ_le_succ (Nat.mul_le_mul_right _ size)
    obtain ⟨emb⟩ := Function.Embedding.nonempty_of_card_le enough
    refine ⟨fun z => emb (key z), ?_⟩
    intro u v hu hv eq w hw
    have raw : key u = key v := emb.injective eq
    have present (z : Z) (hz : A z) (m : Meet P z w) : ∃ x : ↥T, P x.val z := by
      obtain ⟨x, xz, xw⟩ := m
      obtain ⟨y, hy, yz⟩ := cover z hz ⟨x, ⟨w, hw, xw⟩, xz⟩
      exact ⟨⟨y,hy⟩,yz⟩
    unfold key at raw
    split at raw <;> rename_i eu <;> split at raw <;> rename_i ev
    · have pair := Prod.mk.inj (Option.some.inj raw)
      have same : eu.choose = ev.choose := pair.1
      have both : P eu.choose.val u ∧ P eu.choose.val v :=
        ⟨eu.choose_spec, same.symm ▸ ev.choose_spec⟩
      by_cases yes : P eu.choose.val w
      · exact iff_of_true ⟨_,both.1,yes⟩ ⟨_,both.2,yes⟩
      · have eq' : recode eu.choose u = recode eu.choose v := by
          rw [pair.2, same]
        exact Classical.choose_spec (ih (sub eu.choose)) u v hu hv eq' w ⟨hw,yes⟩
    · contradiction
    · contradiction
    · exact iff_of_false (fun h => eu (present u hu h)) (fun h => ev (present v hv h))

/-- Restrict the question type Z to the incident questions of one node. -/
def N (P : X → Z → Prop) (v u : Z) := ¬ Meet P v u

def two (P : X → Z → Prop) (v w : Z) := ∃ u, N P v u ∧ N P u w

theorem localTypes {a s : ℕ} {v : Z} (ha : Cap P (N P v) a)
    (hs : Cap P (two P v) s) :
    ∃ f : Z → Fin (bound a s), ∀ u w, N P v u → N P v w → f u = f w →
      N P u = N P w := by
  obtain ⟨f, h⟩ := rowTypes ha hs
  refine ⟨f, ?_⟩
  intro u w hu hw eq
  funext t
  apply propext
  constructor
  · intro edge meet
    exact edge ((h u w hu hw eq t ⟨u,hu,edge⟩).mpr meet)
  · intro edge meet
    exact edge ((h u w hu hw eq t ⟨w,hw,edge⟩).mp meet)

/-- The partner list can repeat questions. L denotes the small-pattern child.
    For the split choose b = floor(m / (2*d)), so d*b < m. -/
theorem lightMiss {A : Z → Prop} {d m b : ℕ} (ha : Cap P A d)
    (u : Fin m → Z) (inside : ∀ j, A (u j))
    (L : X → Prop) (light : ∀ x, L x →
      (Finset.univ.filter (fun j => P x (u j))).card ≤ b)
    (budget : d * b < m) :
    ∃ j, ∀ x, L x → ¬ P x (u j) := by
  obtain ⟨T, size, good, cover⟩ := hit ha L
  let J (x : X) := Finset.univ.filter (fun j => P x (u j))
  have small : (T.biUnion J).card < m :=
    lt_of_le_of_lt (Finset.card_biUnion_le_card_mul T J b
      (fun x hx => light x (good x hx)))
      (lt_of_le_of_lt (Nat.mul_le_mul_right b size) budget)
  by_contra none
  have all : Finset.univ ⊆ T.biUnion J := by
    intro j _
    have seen : ∃ x, L x ∧ P x (u j) := by
      by_contra no
      exact none ⟨j, fun x lx hx => no ⟨x,lx,hx⟩⟩
    obtain ⟨x, hx, hu⟩ := cover (u j) (inside j) seen
    exact Finset.mem_biUnion.mpr ⟨x,hx,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hu⟩⟩
  have le := Finset.card_le_card all
  rw [Finset.card_univ, Fintype.card_fin] at le
  exact (Nat.not_le_of_lt small) le

#print axioms lightMiss
#print axioms localTypes
#print axioms hit
#print axioms rowTypes

end Fraction
