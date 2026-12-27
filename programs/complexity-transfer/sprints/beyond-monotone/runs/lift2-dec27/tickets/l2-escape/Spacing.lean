import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Push
import Mathlib.Tactic.Ring

/-! An independent representative from each equal-sized group.
B i a j b says that choice a at i conflicts with choice b at j.
Only a cardinal bound on the list of forbidden pairs at each group is needed. -/
namespace Escape.Spacing
open Finset
open scoped Classical
noncomputable section
variable {V A : Type} [Fintype V] [Fintype A] (B : V → A → V → A → Prop)

def ok (S : Finset V) : Finset (V → A) :=
  univ.filter (fun f => ∀ i ∈ S, ∀ j ∈ S, ¬ B i (f i) j (f j))

def events (x : V) (S : Finset V) : Finset (A × V × A) :=
  univ.filter (fun e => e.2.1 ∈ S ∧ B x e.1 e.2.1 e.2.2)

def hit (x : V) (S : Finset V) (e : A × V × A) : Finset (V → A) :=
  (ok B S).filter (fun f => f x = e.1 ∧ f e.2.1 = e.2.2)

lemma cover (symm : ∀ i a j b, B i a j b → B j b i a)
    (self : ∀ i a, ¬ B i a i a) (S : Finset V) (x : V) :
    (ok B S).card ≤ (ok B (insert x S)).card + ∑ e ∈ events B x S, (hit B x S e).card := by
  have sub : ok B S ⊆ ok B (insert x S) ∪ (events B x S).biUnion (hit B x S) := by
    intro f hf
    apply mem_union.mpr
    by_cases h : ∃ j ∈ S, B x (f x) j (f j)
    · right
      obtain ⟨j,hj,hb⟩ := h
      apply mem_biUnion.mpr
      exact ⟨(f x,j,f j), mem_filter.mpr ⟨mem_univ _, hj, hb⟩,
        mem_filter.mpr ⟨hf,rfl,rfl⟩⟩
    · left
      push_neg at h
      refine mem_filter.mpr ⟨mem_univ _, ?_⟩
      intro i hip j hjp
      rcases mem_insert.mp hip with rfl | hi <;> rcases mem_insert.mp hjp with rfl | hj
      · exact self _ _
      · exact h j hj
      · exact fun hb => h i hi (symm _ _ _ _ hb)
      · exact (mem_filter.mp hf).2 i hi j hj
  exact (card_le_card sub).trans ((card_union_le _ _).trans
    (Nat.add_le_add_left card_biUnion_le _))

lemma hit_bound (S : Finset V) {x : V} (hx : x ∉ S)
    (e : A × V × A) (he : e ∈ events B x S) :
    (hit B x S e).card * (Fintype.card A * Fintype.card A) ≤ (ok B (S.erase e.2.1)).card := by
  rcases e with ⟨a,j,b⟩
  have hj : j ∈ S := (mem_filter.mp he).2.1
  have hne : j ≠ x := ne_of_mem_of_not_mem hj hx
  let g (p : (V → A) × A × A) (u : V) :=
    if u = x then p.2.1 else if u = j then p.2.2 else p.1 u
  rw [← Fintype.card_prod, ← card_univ, ← card_product]
  apply card_le_card_of_injOn g
  · intro p hp
    have hf := (mem_filter.mp (mem_product.mp hp).1).1
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    intro u hu v hv
    obtain ⟨nu,su⟩ := mem_erase.mp hu
    obtain ⟨nv,sv⟩ := mem_erase.mp hv
    simpa [g,nu,nv,ne_of_mem_of_not_mem su hx,ne_of_mem_of_not_mem sv hx]
      using (mem_filter.mp hf).2 u su v sv
  · intro p hp q hq eq
    have hp' := (mem_filter.mp (mem_product.mp hp).1).2
    have hq' := (mem_filter.mp (mem_product.mp hq).1).2
    apply Prod.ext
    · funext u
      by_cases ux : u = x
      · subst u
        exact hp'.1.trans hq'.1.symm
      by_cases uj : u = j
      · subst u
        exact hp'.2.trans hq'.2.symm
      simpa [g,ux,uj] using congrFun eq u
    · apply Prod.ext
      · simpa [g] using congrFun eq x
      · simpa [g,hne] using congrFun eq j

theorem spaced [Nonempty A] (symm : ∀ i a j b, B i a j b → B j b i a)
    (self : ∀ i a, ¬ B i a i a)
    (degree : ∀ x S, 4 * (events B x S).card ≤ Fintype.card A * Fintype.card A) :
    ∃ f : V → A, ∀ i j, ¬ B i (f i) j (f j) := by
  let D := Fintype.card A * Fintype.card A
  have dpos : 0 < D := Nat.mul_pos Fintype.card_pos Fintype.card_pos
  have step (S : Finset V) : ∀ x ∉ S, (ok B S).card ≤ 2 * (ok B (insert x S)).card := by
    induction S using Finset.strongInductionOn with
    | _ S ih =>
      intro x hx
      have hb (e) (he : e ∈ events B x S) :
          (hit B x S e).card * D ≤ 2 * (ok B S).card := by
        have hj := (mem_filter.mp he).2.1
        have h := ih _ (erase_ssubset hj) e.2.1 (by simp)
        rw [insert_erase hj] at h
        exact (hit_bound B S hx e he).trans h
      have hs : 2 * (∑ e ∈ events B x S, (hit B x S e).card) ≤ (ok B S).card := by
        apply Nat.le_of_mul_le_mul_right _ dpos
        rw [mul_assoc, sum_mul]
        calc
          _ ≤ 2 * ∑ _e ∈ events B x S, 2 * (ok B S).card :=
            Nat.mul_le_mul_left _ (sum_le_sum hb)
          _ = (ok B S).card * (4 * (events B x S).card) := by
            simp only [sum_const, nsmul_eq_mul, Nat.cast_id]
            ring
          _ ≤ _ := Nat.mul_le_mul_left _ (degree x S)
      have hc := cover B symm self S x
      omega
  have pos (S : Finset V) : 0 < (ok B S).card := by
    induction S using Finset.induction_on with
    | empty => simp [ok, Fintype.card_pos]
    | @insert x S hx ih =>
      have h := step S x hx
      omega
  obtain ⟨f,h⟩ := card_pos.mp (pos univ)
  exact ⟨f, fun i j => (mem_filter.mp h).2 i (mem_univ _) j (mem_univ _)⟩

#print axioms spaced
end
end Escape.Spacing
