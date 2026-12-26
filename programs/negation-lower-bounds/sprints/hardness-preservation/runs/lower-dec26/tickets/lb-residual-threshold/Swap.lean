import Std.Tactic

/- Deterministic part of the graph bound. A string is its predicate of ones.
   A clique is specified by the physical edges which it requires. -/
namespace OrderedEdges

variable {ι E : Type}

abbrev Mask (ι : Type) := ι → Prop
abbrev Test (ι : Type) := Mask ι → Prop

def inc (g : Test ι) : Prop :=
  ∀ X Y, (∀ i, X i → Y i) → g X → g Y

def add (X : Mask ι) (i : ι) : Mask ι := fun t => t = i ∨ X t

def shifts (g : Test ι) (r : ι → Nat) : Prop :=
  ∀ X i j, ¬ X i → ¬ X j → r j < r i → g (add X i) → g (add X j)

open Classical in
noncomputable def weight (w : ι → Nat) (X : Mask ι) : List ι → Nat
  | [] => 0
  | t :: ts => (if X t then w t else 0) + weight w X ts

def threshold (w : ι → Nat) (q : Nat) (xs : List ι) : Test ι :=
  fun X => q ≤ weight w X xs

theorem weight_le (w : ι → Nat) (X Y : Mask ι) (sub : ∀ i, X i → Y i) (xs : List ι) :
    weight w X xs ≤ weight w Y xs := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons t ts ih =>
    rw [weight, weight]
    apply Nat.add_le_add _ ih
    by_cases h : X t
    · rw [if_pos h, if_pos (sub t h)]
      exact Nat.le_refl _
    · rw [if_neg h]
      exact Nat.zero_le _

theorem threshold_inc (w : ι → Nat) (q : Nat) (xs : List ι) :
    inc (threshold w q xs) := by
  intro X Y sub passed
  exact Nat.le_trans passed (weight_le w X Y sub xs)

open Classical in
theorem weight_add (w : ι → Nat) (X : Mask ι) (i : ι) (off : ¬ X i)
    (xs : List ι) (nd : xs.Nodup) :
    weight w (add X i) xs = weight w X xs + (if i ∈ xs then w i else 0) := by
  induction xs with
  | nil => simp [weight]
  | cons t ts ih =>
    obtain ⟨fresh, rest⟩ := List.nodup_cons.mp nd
    rw [weight, weight, ih rest]
    by_cases eq : t = i
    · subst t
      simp [add, off, fresh, Nat.add_comm]
    · simp [add, eq, Ne.symm eq, Nat.add_assoc]

theorem threshold_shifts (w r : ι → Nat) (q : Nat) (xs : List ι)
    (nd : xs.Nodup) (all : ∀ i, i ∈ xs)
    (sorted : ∀ i j, r j < r i → w i ≤ w j) :
    shifts (threshold w q xs) r := by
  classical
  intro X i j hi hj lt passed
  unfold threshold at *
  rw [weight_add w X i hi xs nd, if_pos (all i)] at passed
  rw [weight_add w X j hj xs nd, if_pos (all j)]
  exact Nat.le_trans passed (Nat.add_le_add_left (sorted i j lt) _)

def points (xs : List ι) (B : Mask ι) : Mask ι := fun t => t ∈ xs ∨ B t

/- All ranks are zero based. Lo lists remaining late hits of a sparse witness.
   B contains early positions into which hits have already been moved. -/
theorem lift_tail {g : Test ι} {r : ι → Nat} (mono : inc g) (move : shifts g r)
    (L : Nat) (N : Mask ι) (lo hi : List ι) (B : Mask ι)
    (dn : lo.Nodup) (up : hi.Nodup) (enough : lo.length ≤ hi.length)
    (late : ∀ i ∈ lo, L ≤ r i) (early : ∀ j ∈ hi, r j < L ∧ N j)
    (done : ∀ i, B i → r i < L ∧ N i) (disj : ∀ j ∈ hi, ¬ B j)
    (win : g (points lo B)) : g N := by
  induction lo generalizing hi B with
  | nil =>
    refine mono _ _ ?_ win
    intro t ht
    exact (done t (by simpa [points] using ht)).2
  | cons i is ih =>
    cases hi with
    | nil => simp at enough
    | cons j js =>
      obtain ⟨fi, di⟩ := List.nodup_cons.mp dn
      obtain ⟨fj, dj⟩ := List.nodup_cons.mp up
      have li := late i (by simp)
      have ej := early j (by simp)
      have oi : ¬ points is B i := by
        rintro (h | h)
        · exact fi h
        · exact Nat.not_le.mpr (done i h).1 li
      have oj : ¬ points is B j := by
        rintro (h | h)
        · exact Nat.not_le.mpr ej.1 (late j (List.mem_cons_of_mem _ h))
        · exact disj j (by simp) h
      have step : g (add (points is B) j) := by
        apply move _ _ _ oi oj (Nat.lt_of_lt_of_le ej.1 li)
        refine mono _ _ ?_ win
        simp only [points, add, List.mem_cons, or_assoc]
        exact fun _ h => h
      apply ih js (add B j) di dj (Nat.le_of_succ_le_succ enough)
      · exact fun t ht => late t (List.mem_cons_of_mem _ ht)
      · exact fun t ht => early t (List.mem_cons_of_mem _ ht)
      · rintro t (rfl | h)
        · exact ej
        · exact done t h
      · rintro t ht (rfl | h)
        · exact fj ht
        · exact disj t (List.mem_cons_of_mem _ ht) h
      · refine mono _ _ ?_ step
        rintro t (h | h | h)
        · exact Or.inr (Or.inl h)
        · exact Or.inl h
        · exact Or.inr (Or.inr h)

theorem single_move {g : Test ι} {r : ι → Nat} (mono : inc g) (move : shifts g r)
    {P N : Mask ι} {i j : ι} (loss : ∀ t, P t → t = i ∨ N t)
    (gain : N j) (fresh : ¬ P j) (before : r j < r i) (win : g P) : g N := by
  let B : Mask ι := fun t => P t ∧ t ≠ i
  have wi : g (add B i) := by
    refine mono _ _ ?_ win
    intro t ht
    by_cases eq : t = i
    · exact Or.inl eq
    · exact Or.inr ⟨ht, eq⟩
  have wj := move B i j (fun h => h.2 rfl) (fun h => fresh h.1) before wi
  refine mono _ _ ?_ wj
  rintro t (rfl | h)
  · exact gain
  · exact (loss t h.1).resolve_left h.2

def aside (g : Test ι) (r : ι → Nat) (L k : Nat) : Prop :=
  ∃ lo : List ι, lo.Nodup ∧ lo.length ≤ k ∧ (∀ i ∈ lo, L ≤ r i) ∧
    g (points lo (fun _ => False))

def accepts (cliques : Mask E → Prop) (g : E → Test ι) (X : Mask ι) : Prop :=
  ∃ C, cliques C ∧ ∀ e, C e → g e X

theorem clique_survives {g : E → Test ι} {rank : E → ι → Nat} {L k : Nat}
    {P N : Mask ι} {i : ι} {cliques : Mask E → Prop}
    (mono : ∀ e, inc (g e)) (move : ∀ e, shifts (g e) (rank e))
    (loss : ∀ t, P t → t = i ∨ N t)
    (hits : ∀ e, ∃ hi : List ι, hi.Nodup ∧ k ≤ hi.length ∧
      ∀ j ∈ hi, rank e j < L ∧ N j)
    (gains : ∀ C, cliques C → (∀ e, C e → g e P) →
      ∀ e, C e → ¬ aside (g e) (rank e) L k → ∃ j, N j ∧ ¬ P j ∧ rank e j < rank e i)
    (passes : accepts cliques g P) : accepts cliques g N := by
  obtain ⟨C, hc, hw⟩ := passes
  refine ⟨C, hc, ?_⟩
  intro e he
  by_cases h : aside (g e) (rank e) L k
  · obtain ⟨lo, dn, small, late, win⟩ := h
    obtain ⟨hi, up, big, early⟩ := hits e
    exact lift_tail (mono e) (move e) L N lo hi (fun _ => False)
      dn up (Nat.le_trans small big) late early (fun _ h => h.elim)
      (fun _ _ h => h) win
  · obtain ⟨j, nj, pj, lt⟩ := gains C hc hw e he h
    exact single_move (mono e) (move e) loss nj pj lt (hw e he)

#print axioms threshold_inc
#print axioms threshold_shifts
#print axioms lift_tail
#print axioms single_move
#print axioms clique_survives
end OrderedEdges
