import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Sort
import Mathlib.Order.Fin.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Tagged questions. Q is the type of support indices, T the tag alphabet.
The reader receives a tag without the full position. We model a bit by
its truth condition. All questions can have different supports. -/

namespace TaggedQuestions
open Finset
open scoped Classical

variable {I Q T M U V C H : Type}

def permitted (entry : V → I → M) (block : Q → Finset I)
    (u : U) (v : V) (row : U) (a : Q) (w : V) : Prop :=
  u = row ∧ (v = w ∨ ∀ i ∈ block a, entry v i ≠ entry w i)

def decode (tag : I → T) (entry : V → I → M) (block : Q → Finset I)
    (label : T × M) (a : Q) (w : V) : Prop :=
  ∃ i ∈ block a, tag i = label.1 ∧ label.2 = entry w i

theorem separate (tag : I → T) (entry : V → I → M) (block : Q → Finset I)
    (unique : ∀ a i j, i ∈ block a → j ∈ block a → tag i = tag j → i = j)
    (x : U → I) (u : U) (v : V) (row : U) (a : Q) (w : V)
    (hp : x row ∈ block a) (hq : permitted entry block u v row a w) :
    decode tag entry block (tag (x u), entry v (x u)) a w ↔ v = w := by
  obtain ⟨rfl, e⟩ := hq
  constructor
  · rintro ⟨i, hi, eq, agree⟩
    have h := unique _ _ _ hi hp eq
    subst i
    exact e.resolve_right fun differ => differ _ hp agree
  · rintro rfl
    exact ⟨x u, hp, rfl, rfl⟩

/-- Bound the full triangle by taking, in order, the subsequence
with each fixed row. The comparison word is immaterial to incidence. -/
theorem liftRank [Fintype U] {D n : ℕ} (block : Q → Finset I)
    (cap : ∀ (k : ℕ) (pos : Fin k → I) (set : Fin k → Q),
      (∀ i, pos i ∈ block (set i)) →
      (∀ i j, i < j → pos i ∉ block (set j)) → k ≤ D)
    (x : Fin n → U → I) (row : Fin n → U) (a : Fin n → Q)
    (diag : ∀ i, x i (row i) ∈ block (a i))
    (upper : ∀ i j, i < j → x i (row j) ∉ block (a j)) :
    n ≤ Fintype.card U * D := by
  let J (u : U) := univ.filter fun i => row i = u
  have each (u : U) : #(J u) ≤ D := by
    let e := (J u).orderEmbOfFin rfl
    have er (j) : row (e j) = u := (mem_filter.mp ((J u).orderEmbOfFin_mem rfl j)).2
    apply cap _ (fun i => x (e i) u) (fun i => a (e i))
    · intro i
      simpa only [er i] using diag (e i)
    · intro i j less
      simpa only [er j] using upper (e i) (e j) (e.strictMono less)
  calc
    n = ∑ u, #(J u) := by
      simpa [J] using (sum_card_fiberwise_eq_card_filter univ univ row).symm
    _ ≤ ∑ _ : U, D := sum_le_sum fun u _ => each u
    _ = Fintype.card U * D := by simp

variable [Fintype I] [Fintype U]

noncomputable def values (A : (U → I) → C) (c : C) (u : U) : Finset I :=
  (univ.filter fun x => A x = c).image fun x => x u

theorem injective {s D : ℕ} (entry : V → I → M) (block : Q → Finset I)
    (reach : ∀ G S : Finset I, D ≤ #G → #S ≤ s →
      ∃ a i, i ∈ G ∧ i ∈ block a ∧ ∀ j ∈ block a, j ∉ S)
    (pack : ∀ v w, v ≠ w → ∃ S : Finset I, #S ≤ s ∧ ∀ i ∉ S, entry v i ≠ entry w i)
    (A : (U → I) → C) (B : C → U → V → H) (readBit : H → U → Q → V → Prop)
    (correct : ∀ x u v row a w, x row ∈ block a → permitted entry block u v row a w →
      (readBit (B (A x) u v) row a w ↔ v = w))
    (c : C) (u : U) (large : D ≤ #(values A c u)) : Function.Injective (B c u) := by
  intro v w same
  by_contra diff
  obtain ⟨S, small, apart⟩ := pack v w diff
  obtain ⟨a, i, hi, hit, miss⟩ := reach _ S large small
  obtain ⟨x, hx, rfl⟩ := mem_image.mp hi
  have eq : A x = c := (mem_filter.mp hx).2
  subst c
  have accept := (correct x u w u a w hit ⟨rfl, Or.inl rfl⟩).mpr rfl
  rw [← same] at accept
  exact diff ((correct x u v u a w hit
    ⟨rfl, Or.inr (fun j h => apart j (miss j h))⟩).mp accept)

theorem report [Fintype C] [Fintype V] [Fintype H] {s D : ℕ}
    (entry : V → I → M) (block : Q → Finset I)
    (reach : ∀ G S : Finset I, D ≤ #G → #S ≤ s →
      ∃ a i, i ∈ G ∧ i ∈ block a ∧ ∀ j ∈ block a, j ∉ S)
    (pack : ∀ v w, v ≠ w → ∃ S : Finset I, #S ≤ s ∧ ∀ i ∉ S, entry v i ≠ entry w i)
    (A : (U → I) → C) (B : C → U → V → H) (readBit : H → U → Q → V → Prop)
    (correct : ∀ x u v row a w, x row ∈ block a → permitted entry block u v row a w →
      (readBit (B (A x) u v) row a w ↔ v = w))
    (budget : Fintype.card C * D ^ Fintype.card U < Fintype.card I ^ Fintype.card U) :
    Fintype.card V ≤ Fintype.card H := by
  by_cases big : ∃ c u, D ≤ #(values A c u)
  · obtain ⟨c, u, h⟩ := big
    exact Fintype.card_le_of_injective _ (injective entry block reach pack A B readBit
      correct c u h)
  exfalso
  have each (c : C) : #{x | A x = c} ≤ D ^ Fintype.card U := by
    let rank (x : ↥(univ.filter fun x => A x = c)) : (u : U) → ↥(values A c u) :=
      fun u => ⟨x.val u, mem_image.mpr ⟨x.val, x.property, rfl⟩⟩
    have inj : Function.Injective rank := by
      intro x y h
      exact Subtype.ext (funext fun u => congrArg Subtype.val (congrFun h u))
    have le := Fintype.card_le_of_injective rank inj
    rw [Fintype.card_pi] at le
    simp only [Fintype.card_coe] at le
    refine le.trans ?_
    rw [← card_univ, ← prod_const]
    apply prod_le_prod (fun _ _ => Nat.zero_le _)
    intro u _
    exact le_of_not_ge (fun ge => big ⟨c, u, ge⟩)
  apply (not_le_of_gt budget)
  have h := sum_le_sum (s := univ) (fun c _ => each c)
  rw [sum_card_fiberwise_eq_card_filter univ univ A] at h
  simpa [Fintype.card_fun] using h

#print axioms separate
#print axioms liftRank
#print axioms injective
#print axioms report

end TaggedQuestions
