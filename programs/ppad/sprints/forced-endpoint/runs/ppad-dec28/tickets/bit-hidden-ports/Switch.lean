import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The first count charges disagreements to marked controls or exceptional switches.
The second count bounds marked controls by simultaneous deletion, adapting the
cyclic-start argument of bit-port-parity to partial coverage. Adaptive transcripts,
graph inputs and the meaning of the slots are given in access.md.
-/

namespace HiddenPorts
open Finset Equiv
open scoped Classical
noncomputable section

variable {F I R : Type} [Fintype F] [Fintype I]

theorem switched (marked : Finset F) (q cap : ℕ) (swap : Perm (F × I))
    (seen : F → Finset I) (small : ∀ f, (seen f).card ≤ cap*q)
    (clash : ∀ p : F × I, p.1 ∈ marked ∨ p.2 ∈ seen p.1 ∨
       (swap p).1 ∈ marked ∨ (swap p).2 ∈ seen (swap p).1) :
    Fintype.card F * Fintype.card I ≤
      2 * (marked.card * Fintype.card I + Fintype.card F * (cap*q)) := by
  let flagged (f : F) := (seen f).image (fun i => (f,i))
  let paid := (marked ×ˢ (univ : Finset I)) ∪ univ.biUnion flagged
  have hit (p : F × I) (hp : p.1 ∈ marked ∨ p.2 ∈ seen p.1) : p ∈ paid := by
    apply mem_union.mpr
    rcases hp with hp | hp
    · exact Or.inl (mem_product.mpr ⟨hp, mem_univ _⟩)
    exact Or.inr (mem_biUnion.mpr ⟨p.1, mem_univ _, mem_image.mpr ⟨p.2, hp, rfl⟩⟩)
  have cover : (univ : Finset (F × I)) ⊆ paid ∪ paid.image swap.symm := by
    intro p _
    apply mem_union.mpr
    rcases clash p with a | b | c
    · exact Or.inl (hit p (Or.inl a))
    · exact Or.inl (hit p (Or.inr b))
    exact Or.inr (mem_image.mpr ⟨swap p, hit _ c, swap.symm_apply_apply _⟩)
  have cheap : (univ.biUnion flagged).card ≤ Fintype.card F * (cap*q) := by
    apply card_biUnion_le.trans
    refine (sum_le_card_nsmul _ _ (cap*q) ?_).trans (by simp)
    exact fun f _ => card_image_le.trans (small f)
  have cost : paid.card ≤ marked.card * Fintype.card I + Fintype.card F * (cap*q) := by
    apply (card_union_le _ _).trans
    rw [card_product, card_univ]
    exact Nat.add_le_add_left cheap _
  rw [two_mul]
  have bound := (card_le_card cover).trans ((card_union_le _ _).trans
    (Nat.add_le_add cost (card_image_le.trans cost)))
  simpa only [card_univ, Fintype.card_prod] using bound

theorem deleted (marked : Finset F) (h q cap : ℕ)
    (shift : Fin h → Perm I) (change : I → Fin (h+1) → Perm F)
    (touch : F → Finset I) (small : ∀ g, (touch g).card ≤ q)
    (row : F → I → Fin (h+1) → R)
    (reads : F → I → Fin cap → R → Prop)
    (replay : ∀ f i j, change i j f ∈ marked →
      (∀ r, shift r i ∉ touch (change i j f)) →
      ∃ l, ∀ j', reads f i l (row f i j') ↔ j' = j) :
    marked.card * (h+1) * Fintype.card I ≤
      Fintype.card F * (Fintype.card I * cap) + Fintype.card F * (h+1) * (h*q) := by
  let lost (f : F) := univ.biUnion fun r => (touch f).image (shift r).symm
  have card_lost (f : F) : (lost f).card ≤ h*q := by
    apply card_biUnion_le.trans
    refine (sum_le_card_nsmul _ _ q ?_).trans (by simp)
    exact fun _ _ => card_image_le.trans (small f)
  let trials := marked ×ˢ (univ : Finset (Fin (h+1)))
  let pick (f : F) (i : I) (l : Fin cap) :=
    if p : ∃ j, reads f i l (row f i j) then p.choose else (0 : Fin (h+1))
  let decode (p : F × I × Fin cap) : Σ _ : F × Fin (h+1), I :=
    let j := pick p.1 p.2.1 p.2.2
    ⟨(change p.2.1 j p.1, j), p.2.1⟩
  let bad (p : F × Fin (h+1)) := lost p.1
  have cover : trials.sigma (fun _ => (univ : Finset I)) ⊆
      univ.image decode ∪ univ.sigma bad := by
    rintro ⟨⟨g,j⟩,i⟩ hg
    have mark : g ∈ marked := (mem_product.mp (mem_sigma.mp hg).1).1
    apply mem_union.mpr
    by_cases hi : i ∈ lost g
    · exact Or.inr (mem_sigma.mpr ⟨mem_univ _, hi⟩)
    left
    let f := (change i j).symm g
    have hf : change i j f = g := (change i j).apply_symm_apply _
    have misses : ∀ r, shift r i ∉ touch (change i j f) := by
      rw [hf]
      intro r hr
      exact hi (mem_biUnion.mpr ⟨r, mem_univ _, mem_image.mpr
        ⟨shift r i, hr, (shift r).symm_apply_apply _⟩⟩)
    obtain ⟨l,hl⟩ := replay f i j (by rwa [hf]) misses
    have hp : pick f i l = j := by
      have ht : ∃ v, reads f i l (row f i v) := ⟨j, (hl j).mpr rfl⟩
      unfold pick
      rw [dif_pos ht]
      exact (hl _).mp ht.choose_spec
    refine mem_image.mpr ⟨(f,i,l), mem_univ _, ?_⟩
    change Sigma.mk (change i (pick f i l) f, pick f i l) i =
        (⟨(g,j),i⟩ : Σ _ : F × Fin (h+1), I)
    rw [hp, hf]
  have cost : (univ.sigma bad).card ≤ Fintype.card F * (h+1) * (h*q) := by
    rw [card_sigma]
    refine (sum_le_card_nsmul _ _ (h*q) ?_).trans (by simp)
    exact fun p _ => card_lost p.1
  have bound := (card_le_card cover).trans ((card_union_le _ _).trans
    (Nat.add_le_add card_image_le cost))
  rw [card_sigma, sum_const, Nat.nsmul_eq_mul] at bound
  simpa only [trials, card_product, card_univ, Fintype.card_prod, Fintype.card_fin] using bound

theorem price {n m p q : ℕ} (positive : 0 < n)
    (a : n*m ≤ 2*(p*m+n*(3*q)))
    (b : p*(11+1)*m ≤ n*(m*3)+n*(11+1)*(11*q)) : m ≤ 56*q := by
  apply Nat.le_of_mul_le_mul_left _ positive
  linarith

theorem generalPrice {n m p q h cap : ℕ} (positive : 0 < n)
    (choice : h+1 = 4*cap)
    (a : n*m ≤ 2*(p*m+n*(cap*q)))
    (b : p*(h+1)*m ≤ n*(m*cap)+n*(h+1)*(h*q)) : m ≤ 4*(h+cap)*q := by
  have cp : 0 < cap := by omega
  apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos positive cp)
  rw [choice] at b
  have scaled := Nat.mul_le_mul_left (2*cap) a
  linarith

/-- A named port is in the minority exactly when there is one opposing pair. -/
theorem against {same other : ℕ} (named : 1 ≤ same) (cap : same+other ≤ 3)
    (charged : same ≠ other) :
    (same < other ↔ other = 2) ∧ (other < same ↔ other ≠ 2) ∧
    (other ≤ 2) ∧ (2 ≤ same → other < same) := by
  omega

/-- A positive crossing sign on the right corrects by two units when the
    initial colour is zero. The previous side and the incoming sign determine
    the initial colour. The two corrected boxes retain the original signed sum. -/
theorem reverseUnit (right sink : Bool) :
    let e : ℤ := if sink then 1 else -1
    let a := right ^^ (!sink)
    let add : ℤ := if a then -2 else 2
    let l := (if right then 0 else e) - add
    let r := (if right then e else 0) + add
    l+r=e ∧ (if right then r else l) = -e ∧ (if right then l else r) = 2*e ∧
    (if a then r < 0 ∧ 0 < l else l < 0 ∧ 0 < r) := by
  cases right <;> cases sink <;> decide

#print axioms against
#print axioms reverseUnit
#print axioms generalPrice
#print axioms switched
#print axioms deleted
#print axioms price
end
end HiddenPorts
