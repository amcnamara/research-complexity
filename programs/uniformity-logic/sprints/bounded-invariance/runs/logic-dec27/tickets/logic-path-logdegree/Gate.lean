import Std

namespace LogDegree

/-- Every selector must pass when only the gate neighbors can vote. -/
theorem gate (m passed votes k : Nat)
    (v : votes ≤ passed+3) (p : passed ≤ m) (d : m+3 ≤ k) (ok : k ≤ votes) :
    passed = m ∧ votes = k ∧ k = m+3 := by omega

theorem saturation (required seen : List Nat) (nd : required.Nodup)
    (cover : ∀ x ∈ required, x ∈ seen) (cap : seen.length ≤ required.length) :
    required.Perm seen := by
  induction required generalizing seen with
  | nil =>
    have : seen = [] := by simpa using cap
    subst seen
    exact List.Perm.nil
  | cons a xs ih =>
    obtain ⟨fresh,tail⟩ := List.nodup_cons.mp nd
    have hit : a ∈ seen := cover a (by simp)
    have c : ∀ x ∈ xs, x ∈ seen.erase a := by
      intro x hx
      have ne : x ≠ a := by rintro rfl; exact fresh hx
      exact (List.mem_erase_of_ne ne).mpr (cover x (by simp [hx]))
    have len : (seen.erase a).length ≤ xs.length := by
      rw [List.length_erase_of_mem hit]
      rw [List.length_cons] at cap
      omega
    exact ((ih _ tail c len).cons a).trans (List.perm_cons_erase hit).symm

theorem injectiveOn (children : List Nat) (letter : Nat → Nat)
    (nd : (children.map letter).Nodup) :
    ∀ x ∈ children, ∀ y ∈ children, letter x = letter y → x = y := by
  induction children with
  | nil => simp
  | cons z xs ih =>
    rw [List.map_cons, List.nodup_cons] at nd
    intro x hx y hy eq
    rcases List.mem_cons.mp hx with rfl|a <;> rcases List.mem_cons.mp hy with rfl|b
    · rfl
    · exact (nd.1 (List.mem_map.mpr ⟨y,b,eq.symm⟩)).elim
    · exact (nd.1 (List.mem_map.mpr ⟨x,a,eq⟩)).elim
    · exact ih nd.2 x a y b eq

/-- Three distinct other neighbors exhaust the slack. The input function
    letter represents the unambiguous last coordinate from the graph proof. -/
theorem children (alphabet kids : List Nat) (letter : Nat → Nat) (k : Nat)
    (nd : alphabet.Nodup) (size : k = alphabet.length+3) (cap : kids.length+3 ≤ k)
    (allLetters : ∀ a ∈ alphabet, ∃ x ∈ kids, letter x = a) :
    alphabet.Perm (kids.map letter) ∧
      ∀ x ∈ kids, ∀ y ∈ kids, letter x = letter y → x = y := by
  have h := saturation alphabet (kids.map letter) nd
    (fun a ha => List.mem_map.mpr (allLetters a ha)) (by rw [List.length_map]; omega)
  exact ⟨h,injectiveOn kids letter (h.nodup_iff.mp nd)⟩

/-- Use the first size with k = m+3. Every smaller qualifying graph
    certifies a computation at a radix no greater than m. -/
theorem lower (a m : Nat) (graph accepts : Nat → Prop)
    (mono : ∀ i j, i ≤ j → accepts i → accepts j)
    (necessary : ∀ n, graph n → ∃ b, 2^(b+2) ≤ n ∧ accepts (b^a-1))
    (enough : accepts (m^a-1) → graph (2^(m+2))) :
    (∃ n, 0 < n ∧ n ≤ 2^(m+2) ∧ graph n) ↔ accepts (m^a-1) := by
  constructor
  · rintro ⟨n,_,le,g⟩
    obtain ⟨b,h,ok⟩ := necessary n g
    have bound := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (Nat.le_trans h le)
    exact mono _ _ (Nat.sub_le_sub_right (Nat.pow_le_pow_left (by omega : b ≤ m) a) 1) ok
  · exact fun h => ⟨_,Nat.pow_pos (by decide),Nat.le_refl _,enough h⟩

#print axioms gate
#print axioms children
#print axioms lower
end LogDegree
