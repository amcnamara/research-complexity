import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Card

namespace TableSurvival

/-- The first downward reply in an adaptive computation must be primary.
    The hypothesis step describes gate order for every earlier pair of replies.
    The first conclusion is about the inputs at this same binding. -/
theorem primary {I : Type} (n : ℕ) (P Z Q R : ℕ → I → Prop)
    (a b x y : ℕ → Prop) (T : ℕ → Prop)
    (step : ∀ i, i < n → (∀ j, j < i → (a j → x j) ∧ (b j → y j)) →
      (b i → y i) ∧ (a i → T i) ∧
      (∀ e, P i e → Q i e) ∧ (∀ e, Z i e → R i e))
    (drop : (∀ i, i < n → (a i → x i) ∧ (b i → y i)) → False)
    (detector : ∀ i, i < n → T i → (∃ e, Q i e ∧ R i e) → x i)
    (complete : ∀ i, i < n → a i → ∀ e, P i e ∨ Z i e) :
    ∃ i, i < n ∧ a i ∧ ¬x i ∧ Q i = P i ∧ R i = Z i ∧
      (∀ e, ¬(P i e ∧ Z i e)) := by
  classical
  let ord := fun j => (a j → x j) ∧ (b j → y j)
  have ex : ∃ i, i < n ∧ ¬ ord i := by
    by_contra bad
    apply drop
    intro j hj
    exact Classical.byContradiction fun no => bad ⟨j,hj,no⟩
  let i := Nat.find ex
  obtain ⟨hi, bad⟩ := Nat.find_spec ex
  have before : ∀ j, j < i → ord j := by
    intro j hj
    exact Classical.byContradiction fun hn =>
      Nat.find_min ex hj ⟨lt_trans hj hi, hn⟩
  obtain ⟨sec, en, pos, neg⟩ := step i hi before
  have ha : a i := Classical.byContradiction fun no =>
    bad ⟨fun h => (no h).elim, sec⟩
  have hx : ¬ x i := fun h => bad ⟨fun _ => h, sec⟩
  have clean : ∀ e, Q i e → R i e → False :=
    fun e p z => hx (detector i hi (en ha) ⟨e,p,z⟩)
  refine ⟨i,hi,ha,hx,?_,?_,fun e h => clean e (pos e h.1) (neg e h.2)⟩
  · funext e
    apply propext
    exact ⟨fun h => (complete i hi ha e).resolve_right
      (fun z => clean e h (neg e z)), pos e⟩
  · funext e
    apply propext
    exact ⟨fun h => (complete i hi ha e).resolve_left
      (fun p => clean e (pos e p) h), neg e⟩



variable {c B h J : ℕ}

/-- One comparison word occupies every column except possibly the
    missing label per row. Only fully occupied rows can vary. -/
theorem countBox (S : Finset (Fin c → Fin B)) (occ : Fin c → Fin B → Prop)
    (hb : 0 < B) (cover : ∀ σ ∈ S, ∀ i z, z ≠ σ i → occ i z)
    (full : Finset (Fin c)) (isFull : ∀ i, i ∈ full ↔ ∀ z, occ i z)
    (limit : full.card ≤ h) : S.card ≤ B^h := by
  let code : S → (↥full → Fin B) := fun σ i => σ.val i.val
  have inj : Function.Injective code := by
    intro σ τ eq
    apply Subtype.ext
    funext i
    by_cases hi : i ∈ full
    · exact congrFun eq ⟨i,hi⟩
    · by_contra diff
      apply hi
      apply (isFull i).mpr
      intro z
      by_cases hz : z = σ.val i
      · exact cover τ.val τ.property i z (hz.symm ▸ diff)
      · exact cover σ.val σ.property i z hz
  have le := Fintype.card_le_of_injective code inj
  rw [Fintype.card_coe, Fintype.card_fun, Fintype.card_fin, Fintype.card_coe] at le
  exact le.trans (Nat.pow_le_pow_right hb limit)

/-- Even if labels may choose the binding separately, only J B^h
    of the B^c patterns can be served in this comparison. -/
theorem countSites (S : Finset (Fin c → Fin B))
    (site : ↥S → Fin J) (size : ∀ i, Fintype.card {σ : S // site σ = i} ≤ B^h) :
    S.card ≤ J * B^h := by
  classical
  let code (i : Fin J) : {σ : S // site σ = i} → Fin (B^h) :=
    fun σ => Fin.castLE (size i) (Fintype.equivFin _ σ)
  have inj (i : Fin J) : Function.Injective (code i) := by
    intro a b eq
    apply (Fintype.equivFin _).injective
    apply Fin.ext
    have same := congrArg (fun k : Fin (B^h) => k.val) eq
    exact same
  let loc : ↥S → Fin J × Fin (B^h) := fun σ => (site σ, code (site σ) ⟨σ,rfl⟩)
  have val (σ : S) (i : Fin J) (hi : site σ = i) :
      (loc σ).2 = code i ⟨σ,hi⟩ := by subst i; rfl
  have uniq : Function.Injective loc := by
    intro σ τ eq
    have st : site σ = site τ := congrArg Prod.fst eq
    have same : (loc σ).2 = (loc τ).2 := congrArg Prod.snd eq
    rw [val σ (site τ) st, val τ (site τ) rfl] at same
    exact congrArg Subtype.val (inj _ same)
  simpa only [Fintype.card_coe, Fintype.card_prod, Fintype.card_fin] using
    (Fintype.card_le_of_injective loc uniq)

#print axioms primary
#print axioms countBox
#print axioms countSites
end TableSurvival
