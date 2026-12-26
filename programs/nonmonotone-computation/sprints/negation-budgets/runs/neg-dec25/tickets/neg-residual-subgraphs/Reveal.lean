import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Perm
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite counting form of the adaptive exposure argument (6).
   The pointwise permanent bound on a single residual set is a premise. -/
namespace Reveal
open Finset
open Equiv (Perm)
open scoped Classical
noncomputable section

variable {α : Type} [DecidableEq α] [Fintype α]
abbrev Cells (α : Type) := Finset (α × α)
abbrev Assignment (α : Type) := (α → Option α) → Cells α

def view (S : Finset α) (π : Perm α) : α → Option α :=
  fun i => if i ∈ S then some (π i) else none

omit [Fintype α] in
theorem restrict {S W : Finset α} {π ρ : Perm α}
    (hw : W ⊆ S) (h : view S π = view S ρ) : view W π = view W ρ := by
  funext i
  by_cases hi : i ∈ W
  · have := congrFun h i
    simpa [view, hi, hw hi] using this
  simp [view, hi]

def free (π : Perm α) (K : Finset α) (e : α × α) : Prop :=
  e.1 ∉ K ∧ π.symm e.2 ∉ K

def large (D : Assignment α) (k v : ℕ) (π : Perm α) (S : Finset α) : Prop :=
  ∃ W ⊆ S, W.card ≤ k ∧ v ≤ ((D (view W π)).filter (free π S)).card

/-- Count the good samples by counting surviving cells twice. The
    hypothesis on L is a scalar bound on the number of samples per cell. -/
theorem half {β γ : Type} (samples : Finset β) (F : Finset γ)
    (keep : β → γ → Prop) (v L : ℕ) (room : v < F.card)
    (enough : samples.card * (F.card + v) ≤ 2 * (F.card * L))
    (each : ∀ e ∈ F, L ≤ (samples.filter fun X => keep X e).card) :
    samples.card ≤ 2 * (samples.filter fun X => v ≤ (F.filter (keep X)).card).card := by
  let good (X : β) := v ≤ (F.filter (keep X)).card
  have lower : F.card * L ≤ ∑ X ∈ samples, (F.filter (keep X)).card := by
    have l := sum_le_sum each
    simp only [card_filter] at l ⊢
    rw [sum_comm] at l
    simpa using l
  have upper : (∑ X ∈ samples, (F.filter (keep X)).card) ≤
      samples.card * v + (samples.filter good).card * (F.card-v) := by
    calc
      _ ≤ ∑ X ∈ samples, (v + if good X then F.card-v else 0) := by
        apply sum_le_sum
        intro X _
        have := card_filter_le F (keep X)
        unfold good
        split <;> omega
      _ = _ := by
        rw [sum_add_distrib, ← sum_filter]
        simp
  change _ ≤ 2 * (samples.filter good).card
  apply Nat.le_of_mul_le_mul_right _ (Nat.sub_pos_of_lt room)
  have add : F.card = F.card-v+v := by omega
  nlinarith

/-- Pad the first witness W to exactly k rows K. A set F of cells already
    avoids all endpoints of K. Additional samples cost at most two rows
    per cell, even when the witness depends on the entire permutation. -/
theorem many (D : Assignment α) (π : Perm α) (K W : Finset α)
    (F : Cells α) (k j v : ℕ) (hk : K.card = k) (hw : W ⊆ K)
    (sub : F ⊆ (D (view W π)).filter (free π K)) (room : v < F.card)
    (enough : (Fintype.card α-k).choose j * (F.card + v) ≤
      2 * (F.card * (Fintype.card α-k-2).choose j)) :
    (Fintype.card α-k).choose j ≤
      2 * (((univ : Finset α).powersetCard (k+j)).filter (large D k v π)).card := by
  let B := (univ : Finset α) \ K
  let samples := B.powersetCard j
  let keep (X : Finset α) (e : α × α) := free π (K ∪ X) e
  have b : B.card = Fintype.card α-k := by
    simp only [B, card_sdiff (subset_univ _), card_univ, hk]
  have total : samples.card = (Fintype.card α-k).choose j := by
    rw [show samples = B.powersetCard j from rfl, card_powersetCard,b]
  have each (e : α × α) (he : e ∈ F) :
      (Fintype.card α-k-2).choose j ≤ (samples.filter fun X => keep X e).card := by
    let T : Finset α := {e.1, π.symm e.2}
    have bound : Fintype.card α-k-2 ≤ (B \ T).card := by
      have tiny : T.card ≤ 2 := by
        have ht := card_insert_le e.1 ({π.symm e.2} : Finset α)
        simpa only [T,card_singleton] using ht
      have := le_card_sdiff T B
      omega
    refine (Nat.choose_le_choose j bound).trans ?_
    rw [← card_powersetCard]
    apply card_le_card
    intro X hx
    obtain ⟨hs,len⟩ := mem_powersetCard.mp hx
    have dis : ∀ i ∈ T, i ∉ X :=
      fun _ hi h => (mem_sdiff.mp (hs h)).2 hi
    obtain ⟨_,h₁,h₂⟩ := mem_filter.mp (sub he)
    refine mem_filter.mpr ⟨mem_powersetCard.mpr
      ⟨fun _ hi => (mem_sdiff.mp (hs hi)).1, len⟩, ?_⟩
    exact ⟨fun h => (mem_union.mp h).elim h₁ (dis _ (by simp [T])),
      fun h => (mem_union.mp h).elim h₂ (dis _ (by simp [T]))⟩
  rw [← total]
  refine (half samples F keep v _ room (by rw [total]; exact enough) each).trans ?_
  apply Nat.mul_le_mul_left
  apply card_le_card_of_injOn (fun X => K ∪ X)
  · intro X hx
    obtain ⟨mem,count⟩ := mem_filter.mp hx
    obtain ⟨hs,len⟩ := mem_powersetCard.mp mem
    have dis : Disjoint K X := disjoint_left.mpr fun _ hi h => (mem_sdiff.mp (hs h)).2 hi
    refine mem_filter.mpr ⟨mem_powersetCard.mpr
      ⟨subset_univ _, by rw [card_union_of_disjoint dis, hk, len]⟩, W,
      hw.trans (subset_union_left), (card_le_card hw).trans hk.le, count.trans ?_⟩
    apply card_le_card
    intro e he
    obtain ⟨h,kept⟩ := mem_filter.mp he
    exact mem_filter.mpr ⟨(mem_filter.mp (sub h)).1, kept⟩
  · intro X hx Y hy eq
    have remove (Z : Finset α) (hz : Z ∈ samples) : (K ∪ Z) \ K = Z := by
      have subZ := (mem_powersetCard.mp hz).1
      ext i
      simp only [mem_sdiff,mem_union]
      exact ⟨fun h => h.1.resolve_left h.2,
        fun h => ⟨Or.inr h, (mem_sdiff.mp (subZ h)).2⟩⟩
    exact (remove X (mem_filter.mp hx).1).symm.trans
      ((congrArg (fun Z => Z \ K) eq).trans (remove Y (mem_filter.mp hy).1))


def avoids (L : Cells α) (π : Perm α) : Prop :=
  ∀ e ∈ L, π e.1 ≠ e.2

/-- Fractions are written as integer cross products. The cap A/B is for
    one fixed set of at least v cells on the unexposed square. -/
def Cap (Ω : Finset (Perm α)) (S : Finset α) (v A B : ℕ) : Prop :=
  ∀ π ∈ Ω, ∀ L : Cells α, v ≤ L.card → (∀ e ∈ L, free π S e) →
    let block := Ω.filter fun ρ => view S ρ = view S π
    B * (block.filter (avoids L)).card ≤ A * block.card

/-- In one block of completions, use a common successful witness from any
    member. All other exceptional members must avoid its cells as well. -/
theorem perBlock (D : Assignment α) (S : Finset α)
    (E Ω : Finset (Perm α)) (sub : E ⊆ Ω) (k v A B : ℕ)
    (universal : ∀ π ∈ E, ∀ W : Finset α, W.card ≤ k →
      ∀ e ∈ D (view W π), π e.1 ≠ e.2)
    (cap : Cap Ω S v A B) :
    B * (E.filter fun π => large D k v π S).card ≤ A * Ω.card := by
  let G := E.filter fun π => large D k v π S
  let blocks := Ω.image (view S)
  have gm : Set.MapsTo (view S) (↑G) (↑blocks) :=
    fun _ h => mem_image_of_mem _ (sub (mem_filter.mp h).1)
  have om : Set.MapsTo (view S) (↑Ω) (↑blocks) :=
    fun _ h => mem_image_of_mem _ h
  change B * G.card ≤ A * Ω.card
  rw [card_eq_sum_card_fiberwise gm, card_eq_sum_card_fiberwise om, mul_sum, mul_sum]
  apply sum_le_sum
  intro y _
  by_cases h : (G.filter fun π => view S π = y).Nonempty
  · obtain ⟨π,hπ⟩ := h
    obtain ⟨mem,eq⟩ := mem_filter.mp hπ
    subst y
    obtain ⟨he,W,hw,hk,len⟩ := mem_filter.mp mem
    let L := (D (view W π)).filter (free π S)
    have bound := cap π (sub he) L len (fun _ h => (mem_filter.mp h).2)
    refine le_trans (Nat.mul_le_mul_left _ (card_le_card ?_)) bound
    intro ρ hr
    obtain ⟨memρ,same⟩ := mem_filter.mp hr
    have hE := (mem_filter.mp memρ).1
    refine mem_filter.mpr ⟨mem_filter.mpr ⟨sub hE,same⟩, ?_⟩
    intro e hL
    apply universal ρ hE W hk e
    rw [restrict hw same]
    exact (mem_filter.mp hL).1
  · rw [not_nonempty_iff_eq_empty.mp h]
    simp

/-- E consists of permutations satisfying (6). After padding the witness
    to k rows K, F is any sufficiently large set of cells still free.
    j is the extra sample size, so k+j rows in all are exposed. -/
theorem bound (D : Assignment α) (E Ω : Finset (Perm α)) (sub : E ⊆ Ω)
    (k j v A B : ℕ)
    (first : ∀ π ∈ E, ∃ (K W : Finset α) (F : Cells α), K.card = k ∧ W ⊆ K ∧
      F ⊆ (D (view W π)).filter (free π K) ∧ v < F.card ∧
      (Fintype.card α-k).choose j * (F.card+v) ≤
        2 * (F.card * (Fintype.card α-k-2).choose j))
    (universal : ∀ π ∈ E, ∀ W : Finset α, W.card ≤ k →
      ∀ e ∈ D (view W π), π e.1 ≠ e.2)
    (cap : ∀ S : Finset α, S.card = k+j → Cap Ω S v A B) :
    B * (E.card * (Fintype.card α-k).choose j) ≤
      2 * ((Fintype.card α).choose (k+j) * (A * Ω.card)) := by
  let samples := (univ : Finset α).powersetCard (k+j)
  have lo (π : Perm α) (h : π ∈ E) :
      (Fintype.card α-k).choose j ≤ 2 * (samples.filter (large D k v π)).card := by
    obtain ⟨K,W,F,hk,hw,subF,room,enough⟩ := first π h
    exact many D π K W F k j v hk hw subF room enough
  have hi (S : Finset α) (h : S ∈ samples) :
      B * (E.filter fun π => large D k v π S).card ≤ A * Ω.card :=
    perBlock D S E Ω sub k v A B universal (cap S (mem_powersetCard.mp h).2)
  have h₁ := sum_le_sum lo
  have h₂ := sum_le_sum hi
  rw [← mul_sum, show (∑ _π ∈ E, (Fintype.card α-k).choose j) =
      E.card * (Fintype.card α-k).choose j by simp] at h₁
  rw [← mul_sum, show (∑ _S ∈ samples, A * Ω.card) =
      (Fintype.card α).choose (k+j) * (A * Ω.card) by simp [samples]] at h₂
  simp only [card_filter] at h₁ h₂
  rw [sum_comm] at h₁
  refine (Nat.mul_le_mul_left B h₁).trans ?_
  rw [Nat.mul_left_comm]
  exact Nat.mul_le_mul_left 2 h₂

end
end Reveal
#print axioms Reveal.half
#print axioms Reveal.many
#print axioms Reveal.perBlock
#print axioms Reveal.bound
