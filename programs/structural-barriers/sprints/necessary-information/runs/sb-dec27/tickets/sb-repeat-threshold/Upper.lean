import Graph

/-! Finite upper bound with arbitrary positive digit cap. -/
namespace Threshold
open Tree
open scoped Classical

lemma split_digits (n b : ℕ) (hb : 0 < b) :
    ∃ ds : List ℕ, ds.sum = n ∧ (∀ d ∈ ds, 0 < d ∧ d ≤ b) ∧
      ds.length = (n+b-1)/b := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases z : n = 0
    · subst n
      exact ⟨[],rfl,by simp,by rw [Nat.div_eq_of_lt (by omega)]; rfl⟩
    by_cases le : n ≤ b
    · refine ⟨[n],by simp,?_,?_⟩
      · intro d hd
        simp only [List.mem_singleton] at hd
        exact hd.symm ▸ And.intro (by omega : 0 < n) le
      rw [show n+b-1 = n-1+b by omega,Nat.add_div_right _ hb,Nat.div_eq_of_lt (by omega)]
      rfl
    obtain ⟨ds,e,w,len⟩ := ih (n-b) (by omega)
    refine ⟨b :: ds,by rw [List.sum_cons,e]; omega,?_,?_⟩
    · intro d hd
      rcases List.mem_cons.mp hd with rfl|t
      · exact ⟨hb,le_rfl⟩
      exact w _ t
    rw [List.length_cons,len,show n+b-1 = n-b+b-1+b by omega,Nat.add_div_right _ hb]

/-- Every input is allowed. Only the first n positions of each address
and the first 2^n cells can be queried, including on inconsistent walks.
The lower-level representation runs on arbitrary extensions of these bits. -/
theorem upper (n b : ℕ) (hb : 0 < b) :
    ∃ (G : Type) (_inst : Fintype G) (P : Graph G),
      P.legal n (2^n) ∧ Fintype.card G + 4 ≤ (2*((n+b-1)/b)+11)*2^n ∧
      ∀ y : Input, ((P.execute y).addr.length ≤ 2*n + 2*b) ∧
      (∀ j < n, ∀ a, (j,a) ∈ (P.execute y).addr) ∧
      (P.execute y).cells.Perm (List.range (2^n)) ∧
      ((P.execute y).out = true ↔
        (∀ j < n, y.bit j false = y.bit j true) ∧ y.table (y.index 0 n) = true) := by
  obtain ⟨ds,rfl,H,L⟩ := split_digits n b hb
  refine ⟨(program ds).Gate,inferInstance,(program ds).realize,realize_legal (well_formed ds),?_,?_⟩
  · rw [Fintype.card_coe,← L]
    exact inventory ds fun d hd => (H d hd).1
  intro y
  rw [Tree.execute]
  have ok := run_program y ds b fun d hd => (H d hd).2
  refine ⟨ok.length,fun j hj a => ok.coverage j (Nat.zero_le _) (by omega) a,?_,?_⟩
  · simpa [List.range_eq_range'] using ok.cells
  simpa [Input.agree] using ok.value

#print axioms upper
end Threshold
