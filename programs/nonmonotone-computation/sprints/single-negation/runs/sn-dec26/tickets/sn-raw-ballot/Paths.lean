import Std

namespace RawPath

variable {I : Type} {active : I → Prop} {lt : I → I → Prop}

/-- The height is measured in vertices. -/
def chain (r : I → I → Prop) (S : I → Prop) (xs : List I) :=
  xs.Pairwise r ∧ ∀ i ∈ xs, S i

structure Height (r : I → I → Prop) (S : I → Prop) (k : Nat) : Prop where
  existsPath : ∃ xs, chain r S xs ∧ xs.length = k
  maxPath : ∀ xs, chain r S xs → xs.length ≤ k

/-- A vertex comparable to every member of a chain can be inserted. -/
theorem insert (tr : ∀ i j k, active i → active j → active k →
    lt i j → lt j k → lt i k)
    {i : I} (ai : active i) (xs : List I) (valid : chain lt active xs)
    (com : ∀ j ∈ xs, lt j i ∨ lt i j) :
    ∃ ys, chain lt active ys ∧ ys.length = xs.length+1 ∧
      ∀ j ∈ ys, j = i ∨ j ∈ xs := by
  induction xs with
  | nil => exact ⟨[i], by simp [chain,ai]⟩
  | cons x xs ih =>
    obtain ⟨⟨rel,pw⟩,head,tail⟩ :
        ((∀ j ∈ xs, lt x j) ∧ xs.Pairwise lt) ∧ active x ∧ (∀ j ∈ xs, active j) :=
      ⟨List.pairwise_cons.mp valid.1,valid.2 x (by simp),
        fun j hj => valid.2 j (List.mem_cons_of_mem _ hj)⟩
    rcases com x (by simp) with left | right
    · obtain ⟨ys,ok,sz,mem⟩ := ih ⟨pw,tail⟩
        (fun j h => com j (List.mem_cons_of_mem _ h))
      refine ⟨x::ys,⟨List.pairwise_cons.mpr ⟨?_,ok.1⟩,?_⟩,by simp [sz],?_⟩
      · intro j hj
        rcases mem j hj with rfl | old
        · exact left
        exact rel j old
      · intro j hj
        rcases List.mem_cons.mp hj with rfl | old
        · exact head
        exact ok.2 j old
      intro j hj
      rcases List.mem_cons.mp hj with rfl | old
      · exact .inr (by simp)
      exact (mem j old).imp_right (List.mem_cons_of_mem _)
    · refine ⟨i::x::xs,⟨List.pairwise_cons.mpr ⟨?_,valid.1⟩,?_⟩,rfl,?_⟩
      · intro j hj
        rcases List.mem_cons.mp hj with rfl | hj
        · exact right
        exact tr _ _ _ ai head (tail _ hj) right (rel _ hj)
      · intro j hj
        rcases List.mem_cons.mp hj with rfl | old
        · exact ai
        exact valid.2 j old
      exact fun _ h => List.mem_cons.mp h

variable {m : Nat} {cost : I → Nat} {conflict : I → I → Prop}
    {answer cover : I → Prop}

/-- Under a vanishing override, accepted candidates see the full height.
    A rejecting candidate sees a chain that can be enlarged. -/
theorem compare (tr : ∀ i j k, active i → active j → active k →
    lt i j → lt j k → lt i k)
    (all : Height lt active m)
    (sub : ∀ i, Height lt (fun j => active j ∧ conflict i j) (cost i))
    (acc : ∀ i, answer i → cover i ∧ ∀ j, active j → conflict i j)
    (rej : ∀ i, cover i → ¬answer i → active i ∧
      ∀ j, active j → conflict i j → lt j i ∨ lt i j) :
    (∃ i, answer i) ↔ ∃ i, cover i ∧ m ≤ cost i := by
  constructor
  · rintro ⟨i,yes⟩
    obtain ⟨xs,ok,h⟩ := all.existsPath
    refine ⟨i,(acc i yes).1,?_⟩
    rw [← h]
    exact (sub i).maxPath xs ⟨ok.1,fun j hj =>
      ⟨ok.2 j hj,(acc i yes).2 j (ok.2 j hj)⟩⟩
  · rintro ⟨i,b,le⟩
    refine ⟨i,Classical.byContradiction ?_⟩
    intro n
    obtain ⟨xs,ok,h⟩ := (sub i).existsPath
    obtain ⟨ys,valid,len,_⟩ := insert tr (rej i b n).1 xs
      ⟨ok.1,fun j hj => (ok.2 j hj).1⟩
      (fun j hj => (rej i b n).2 j (ok.2 j hj).1 (ok.2 j hj).2)
    have := all.maxPath _ valid
    omega

#print axioms insert
#print axioms compare

end RawPath

namespace Draws

variable {S V : Type}

/-- A discrete uniform label table can contain repeated labels.
    This counts good histories without assuming independent events. -/
def count (next : Nat → S → V → S) (ok : Nat → S → V → Bool)
    (samples : List V) : Nat → Nat → S → Nat
  | 0, _, _ => 1
  | n+1, j, x => ((samples.filter (ok j x)).map (fun v =>
      count next ok samples n (j+1) (next j x v))).sum

private theorem sumBound (f : V → Nat) (b : Nat) (xs : List V)
    (lo : ∀ v ∈ xs, b ≤ f v) : xs.length*b ≤ (xs.map f).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have a := lo x (by simp)
    have t := ih (fun v hv => lo v (List.mem_cons_of_mem x hv))
    simp only [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul]
    omega

theorem many (next : Nat → S → V → S) (ok : Nat → S → V → Bool)
    (valid : Nat → S → Prop) (samples : List V) (a : Nat)
    (pass : ∀ j x, valid j x → a ≤ (samples.filter (ok j x)).length)
    (step : ∀ j x, valid j x → ∀ v ∈ samples, ok j x v → valid (j+1) (next j x v))
    (n j : Nat) (x : S) (state : valid j x) :
    a^n ≤ count next ok samples n j x := by
  induction n generalizing j x with
  | zero => simp [count]
  | succ n ih =>
    rw [count,Nat.pow_succ,Nat.mul_comm]
    apply Nat.le_trans (Nat.mul_le_mul_right _ (pass j x state))
    apply sumBound
    intro v hv
    obtain ⟨mem,h⟩ := List.mem_filter.mp hv
    exact ih _ _ (step j x state v mem h)

#print axioms many

end Draws
