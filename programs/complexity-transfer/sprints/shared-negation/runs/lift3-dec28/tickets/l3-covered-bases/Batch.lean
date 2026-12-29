import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/-! Restrict a data slice by at most k output bits to avoid a list of
size below 2^k or make the whole output constant. The affine application
uses coordinates of the quotient by the free solution directions. -/
namespace CoveredBatch

theorem restrict {X I : Type*} (f : X → I → Bool) (k : ℕ)
    (S : Set X) (L : Finset (I → Bool)) (ne : S.Nonempty) (small : L.card < 2^k) :
    ∃ T : Set X, ∃ A : Finset I, T ⊆ S ∧ T.Nonempty ∧ A.card ≤ k ∧
      (∀ x ∈ T, ∀ y ∈ S, (∀ i ∈ A, f x i = f y i) → y ∈ T) ∧
      (∀ x ∈ T, f x ∈ L → ∀ y ∈ T, f y = f x) := by
  classical
  induction k generalizing S L with
  | zero =>
    have h : L = ∅ := Finset.card_eq_zero.mp (by simpa using small)
    exact ⟨S, ∅, Set.Subset.rfl, ne, by simp, fun _ _ _ hs _ ↦ hs,
      fun _ _ hn ↦ by simp [h] at hn⟩
  | succ k ih =>
    by_cases var : ∃ x ∈ S, ∃ y ∈ S, ∃ i, f x i ≠ f y i
    · obtain ⟨x,hx,y,hy,i,hd⟩ := var
      have half : ∃ b : Bool, (L.filter fun v ↦ v i = b).card < 2^k := by
        have cnt := Finset.filter_card_add_filter_neg_card_eq_card (s := L) (fun v ↦ v i = true)
        simp only [Bool.not_eq_true] at cnt
        rw [Nat.pow_succ] at small
        by_cases a : (L.filter fun v ↦ v i = true).card < 2^k
        · exact ⟨true, a⟩
        · exact ⟨false, by omega⟩
      obtain ⟨b,hb⟩ := half
      have ns : {z ∈ S | f z i = b}.Nonempty := by
        have h : f x i = b ∨ f y i = b := by
          revert hd
          generalize f x i = u; generalize f y i = v
          cases u <;> cases v <;> cases b <;> decide
        exact h.elim (fun e ↦ ⟨x,hx,e⟩) (fun e ↦ ⟨y,hy,e⟩)
      obtain ⟨T,A,sub,nt,ck,stable,done⟩ := ih _ _ ns hb
      refine ⟨T,insert i A,fun z hz ↦ (sub hz).1,nt,?_,?_,?_⟩
      · exact le_trans (Finset.card_insert_le i A) (Nat.add_le_add_right ck 1)
      · intro z hz w hw same
        refine stable z hz w ⟨hw,?_⟩ (fun j hj ↦ same j (Finset.mem_insert_of_mem hj))
        exact (same i (Finset.mem_insert_self i A)).symm.trans (sub hz).2
      · exact fun z hz hL ↦ done z hz (Finset.mem_filter.mpr ⟨hL,(sub hz).2⟩)
    · push_neg at var
      exact ⟨S,∅,Set.Subset.rfl,ne,by simp,fun _ _ _ h _ ↦ h,
        fun x hx _ y hy ↦ funext (var y hy x hx)⟩

/-- Every data corner can hit the same right side after its own free
adjustment. Distinct adjusted solutions imply the residual count. -/
theorem survivors {X Z V : Type*} [Fintype X] (v : X → Z → V)
    (inj : ∀ x y z w, v x z = v y w → x = y)
    (answers : Finset V) (hit : ∀ x, ∃ z, v x z ∈ answers) :
    Fintype.card X ≤ answers.card := by
  choose z hz using hit
  let select : X → ↥answers := fun x ↦ ⟨v x (z x), hz x⟩
  have hi : Function.Injective select :=
    fun x y e ↦ inj x y _ _ (congrArg Subtype.val e)
  simpa using Fintype.card_le_of_injective select hi

theorem least {X : Type*} [Preorder X] (P F : X → Prop) (mono : Monotone F) :
    let ext := fun x ↦ ∃ y, y ≤ x ∧ P y ∧ F y
    Monotone ext ∧ (∀ x, P x → (ext x ↔ F x)) ∧
      ∀ x, (∀ y, y ≤ x → P y → y = x) → (P x → ¬ F x) → ¬ ext x := by
  refine ⟨?_,?_,?_⟩
  · rintro x y h ⟨z,hz,p,f⟩
    exact ⟨z,hz.trans h,p,f⟩
  · intro x p
    exact ⟨fun ⟨_,h,_,f⟩ ↦ mono h f, fun f ↦ ⟨x,le_rfl,p,f⟩⟩
  · rintro x low bad ⟨y,h,p,f⟩
    obtain rfl := low y h p
    exact bad p f

#print axioms restrict
#print axioms survivors
#print axioms least
end CoveredBatch
