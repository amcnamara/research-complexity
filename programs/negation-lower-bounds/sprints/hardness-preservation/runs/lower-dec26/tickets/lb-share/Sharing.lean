import Mathlib.Data.Set.Lattice
import Mathlib.Tactic.Tauto
import Mathlib.Tactic.NormNum

/-! A family V contains the simultaneous requirements possible on the wires
built so far. Treat a wire and its complement together. Adjoining one new
gate lets every old requirement additionally fix its value in either direction.
No assumption bounds the number of uses of a wire. -/
namespace SharePartition
open scoped Classical
open Set
variable {α : Type*} {U V : Set (Set α)} {A B C : Set α} {p : ℕ}

def Wire (V : Set (Set α)) (A : Set α) : Prop :=
  ∀ C ∈ V, C ∩ A ∈ V ∧ C ∩ Aᶜ ∈ V

theorem flip (h : Wire V A) : Wire V Aᶜ := by
  intro C hc
  simpa only [compl_compl] using (h C hc).symm

inductive Add (V : Set (Set α)) (A : Set α) : Set α → Prop
  | skip {C} : C ∈ V → Add V A C
  | yes {C} : C ∈ V → Add V A (C ∩ A)
  | no {C} : C ∈ V → Add V A (C ∩ Aᶜ)
  | null : Add V A ∅

theorem reuse (w : Wire V A) (B : Set α) : Wire (Add V B) A := by
  intro C hc
  change Add V B C at hc
  cases hc with
  | skip h => exact ⟨.skip (w _ h).1, .skip (w _ h).2⟩
  | yes h =>
    rw [inter_right_comm, inter_right_comm _ B Aᶜ]
    exact ⟨.yes (w _ h).1, .yes (w _ h).2⟩
  | no h =>
    rw [inter_right_comm, inter_right_comm _ Bᶜ Aᶜ]
    exact ⟨.no (w _ h).1, .no (w _ h).2⟩
  | null => simp only [empty_inter]; exact ⟨.null, .null⟩

theorem added (V : Set (Set α)) (A : Set α) : Wire (Add V A) A := by
  intro C hc
  change Add V A C at hc
  cases hc with
  | skip h => exact ⟨.yes h, .no h⟩
  | yes h =>
    simp only [inter_assoc, inter_self, inter_compl_self, inter_empty]
    exact ⟨.yes h, .null⟩
  | no h =>
    simp only [inter_assoc, inter_self, compl_inter_self, inter_empty]
    exact ⟨.null, .no h⟩
  | null => simp only [empty_inter]; exact ⟨.null, .null⟩

/-- OR is the complement of an AND on flipped wires. -/
inductive Built (U : Set (Set α)) : ℕ → Set (Set α) → Prop
  | base : Built U 0 U
  | gate {p V A B} : Built U p V → Wire V A → Wire V B →
      Built U (p + 1) (Add V (A ∩ B))

def Partition (U : Set (Set α)) (p : ℕ) (A : Set α) : Prop :=
  ∃ l : List (Set α), l.length ≤ 2 ^ p ∧ (∀ C ∈ l, C ∈ U) ∧
    ∀ x, (l.filter (fun C => decide (x ∈ C))).length = if x ∈ A then 1 else 0

theorem empty (U : Set (Set α)) (p : ℕ) : Partition U p ∅ := by
  exact ⟨[], by simp⟩

theorem extra (h : Partition U p A) : Partition U (p + 1) A := by
  obtain ⟨l, hl, rest⟩ := h
  exact ⟨l, by rw [pow_succ]; omega, rest⟩

theorem join (ha : Partition U p A) (hb : Partition U p B)
    (hd : ∀ x, x ∈ A → x ∈ B → False) : Partition U (p + 1) (A ∪ B) := by
  obtain ⟨a, hla, hva, hxa⟩ := ha
  obtain ⟨b, hlb, hvb, hxb⟩ := hb
  refine ⟨a ++ b, by rw [List.length_append, pow_succ]; omega, ?_, ?_⟩
  · intro C hc
    exact (List.mem_append.mp hc).elim (hva C) (hvb C)
  · intro x
    rw [List.filter_append, List.length_append, hxa, hxb]
    by_cases hx : x ∈ A
    · simp [hx, show x ∉ B from hd x hx]
    · simp [hx]

theorem expand (built : Built U p V) (req : C ∈ V) : Partition U p C := by
  induction built generalizing C with
  | base =>
    refine ⟨[C], by simp, by simpa using req, ?_⟩
    intro x
    by_cases hx : x ∈ C <;> simp [hx]
  | @gate p V A B _ wa wb ih =>
    change Add V (A ∩ B) C at req
    cases req with
    | skip h => exact extra (ih h)
    | null => exact empty _ _
    | yes h =>
      rw [← inter_assoc]
      exact extra (ih (wb _ (wa _ h).1).1)
    | @no D h =>
      have eq : D ∩ (A ∩ B)ᶜ = (D ∩ Aᶜ) ∪ ((D ∩ A) ∩ Bᶜ) := by
        ext x
        simp only [mem_inter_iff, mem_compl_iff, mem_union]
        tauto
      rw [eq]
      exact join (ih (wa D h).2) (ih (wb _ (wa D h).1).2)
        (fun _ hl hr => hl.2 hr.1.2)

#print axioms flip
#print axioms reuse
#print axioms added
#print axioms expand
end SharePartition
