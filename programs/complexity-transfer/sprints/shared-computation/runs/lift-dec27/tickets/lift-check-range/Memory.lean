import Mathlib.Data.Finset.Card
import Mathlib.Logic.Function.Basic

/-!
Strict width throughout a change of remembered positions. The natural rank is
a reverse topological number of a physical rectangle. One rank may have many
stored states, including states reached from different parents.
-/
namespace CheckRange

abbrev Word (ι : Type) := ι → Bool
variable {ι O : Type} {t : ℕ} {S : Word ι → O → Prop}

def Fits (J : Finset ι) (z a : Word ι) : Prop :=
  ∀ i ∈ J, z i = a i

-- A finite binary tree is enough on the source side. Its two child cubes
-- may enlarge the parent and overlap. Even the root and leaves have width < t.
inductive Proof (t : ℕ) (S : Word ι → O → Prop) : Finset ι → Word ι → Prop
  | leaf {J a} (small : J.card < t) (o : O)
      (valid : ∀ z, Fits J z a → S z o) : Proof t S J a
  | step {J a L b R c} (small : J.card < t)
      (cover : ∀ z, Fits J z a → Fits L z b ∨ Fits R z c)
      (left : Proof t S L b) (right : Proof t S R c) : Proof t S J a

-- Graft the continuation without introducing a unary node.
theorem graft {J I : Finset ι} {a b : Word ι}
    (small : J.card < t) (sub : ∀ z, Fits J z a → Fits I z b)
    (p : Proof t S I b) : Proof t S J a := by
  cases p with
  | leaf _ o valid => exact .leaf small o fun z hz => valid z (sub z hz)
  | step _ cover l r => exact .step small (fun z hz => cover z (sub z hz)) l r

variable [DecidableEq ι]

-- Split on the missing positions one at a time, keeping both answers.
theorem fill {I : Finset ι} (small : I.card < t) (k : ℕ) :
    ∀ (L : Finset ι) (a : Word ι), L ⊆ I → I.card ≤ L.card + k →
      (∀ b, Fits L b a → Proof t S I b) → Proof t S L a := by
  induction k with
  | zero =>
    intro L a hL hk all
    have e := Finset.eq_of_subset_of_card_le hL (by simpa using hk)
    subst L
    exact all a fun _ _ => rfl
  | succ k ih =>
    intro L a hL hk all
    by_cases hs : I ⊆ L
    · have e := Finset.Subset.antisymm hL hs
      subst L
      exact all a fun _ _ => rfl
    obtain ⟨i, hi, hn⟩ := Finset.not_subset.mp hs
    have parts (v : Bool) : Proof t S (insert i L) (Function.update a i v) := by
      apply ih _ _ (Finset.insert_subset hi hL)
      · rw [Finset.card_insert_of_not_mem hn]
        omega
      · intro b hb
        apply all b
        intro j hj
        have ne : j ≠ i := by rintro rfl; exact hn hj
        simpa [ne] using hb j (Finset.mem_insert_of_mem hj)
    refine .step (lt_of_le_of_lt (Finset.card_le_card hL) small) ?_ (parts false) (parts true)
    intro z hz
    have one : Fits (insert i L) z (Function.update a i (z i)) := by
      intro j hj
      by_cases e : j = i
      · subst j
        exact (Function.update_self i (z i) a).symm
      · simpa [e] using hz j ((Finset.mem_insert.mp hj).resolve_left e)
    cases h : z i
    · rw [h] at one
      exact Or.inl one
    · rw [h] at one
      exact Or.inr one

-- The same support I must work for every completion. There is no width
-- requirement on the union of I and J. First forget, then split.
theorem changeMemory {J I : Finset ι} {a : Word ι}
    (small : J.card < t) (nextSmall : I.card < t)
    (available : ∀ z, Fits J z a → Proof t S I z) : Proof t S J a := by
  have drop : ∀ z, Fits J z a → Fits (J ∩ I) z a :=
    fun _ hz i hi => hz i (Finset.mem_inter.mp hi).1
  apply graft small drop
  apply fill nextSmall I.card _ _ Finset.inter_subset_right (by omega)
  intro b hb
  let z : Word ι := fun i => if i ∈ I then b i else a i
  have hz : Fits J z a := by
    intro i hi
    by_cases h : i ∈ I
    · exact (if_pos h).trans (hb i (Finset.mem_inter.mpr ⟨hi, h⟩))
    · exact if_neg h
  apply graft nextSmall _ (available z hz)
  intro u hu i hi
  exact (hu i hi).trans (if_pos hi).symm

-- P v J a says that the rectangle at v has a stored cell fixing J to a.
-- A continuation at a smaller rank may itself discard the old memory.
theorem descend (P : ℕ → Finset ι → Word ι → Prop)
    (invariant : ∀ v J a, P v J a →
      J.card < t ∧ ((∃ o, ∀ z, Fits J z a → S z o) ∨
        ∃ u I, u < v ∧ I.card < t ∧ ∀ z, Fits J z a → P u I z)) :
    ∀ v J a, P v J a → Proof t S J a := by
  intro v
  induction v using Nat.strong_induction_on with
  | h v ih =>
    intro J a hP
    obtain ⟨hs, terminal | next⟩ := invariant v J a hP
    · obtain ⟨o, ho⟩ := terminal
      exact .leaf hs o ho
    · obtain ⟨u, I, hu, hi, step⟩ := next
      exact changeMemory hs hi fun z hz => ih u hu I z (step z hz)

#print axioms CheckRange.graft
#print axioms CheckRange.fill
#print axioms CheckRange.changeMemory
#print axioms CheckRange.descend
end CheckRange
