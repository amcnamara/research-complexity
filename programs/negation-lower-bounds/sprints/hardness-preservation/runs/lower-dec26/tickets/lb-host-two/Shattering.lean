import Std
namespace Two.Shattering

variable {I A B C : Type}

/-- Either the old or the resampled answer must be wrong. -/
theorem compare (f : A → B → Bool) (label : A → C) (predict : C → B → Bool)
    (x y : A) (j : B) (same : label x = label y) (diff : f x j ≠ f y j) :
    f x j ≠ predict (label x) j ∨ f y j ≠ predict (label y) j := by
  by_cases h : f x j = predict (label x) j
  · exact Or.inr fun e => diff (h.trans (same ▸ e.symm))
  · exact Or.inl h

def keep (target : I → I) (i : I) (mark : I → Bool) : Nat :=
  if mark i && !(mark (target i)) then 1 else 0

def score (target : I → I) (sources : List I) (mark : I → Bool) :=
  (sources.map (fun i => keep target i mark)).sum

theorem add (ms : List A) (f g : A → Nat) :
    (ms.map (fun m => f m + g m)).sum = (ms.map f).sum + (ms.map g).sum := by
  induction ms with
  | nil => rfl
  | cons x t ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega

theorem total (target : I → I) (sources : List I) (ms : List (I → Bool))
    (fair : ∀ i ∈ sources, 4*(ms.map (keep target i)).sum = ms.length) :
    4*(ms.map (score target sources)).sum = ms.length * sources.length := by
  induction sources with
  | nil =>
    have empty : (ms.map (score target [])).sum = 0 := by
      clear fair
      induction ms with
      | nil => rfl
      | cons m t ih =>
        simp only [List.map_cons, List.sum_cons, ih]
        exact Nat.zero_add _
    rw [empty]
    simp
  | cons i is ih =>
    have he : score target (i :: is) = fun m => keep target i m + score target is m := by
      funext m
      rfl
    rw [he, add, Nat.mul_add, fair i (by simp), ih (by
      intro j hj
      exact fair j (by simp [hj])), List.length_cons, Nat.mul_succ, Nat.add_comm]

theorem select (target : I → I) (sources : List I) (ms : List (I → Bool)) (ne : ms ≠ [])
    (fair : ∀ i ∈ sources, 4*(ms.map (keep target i)).sum = ms.length) :
    ∃ m ∈ ms, sources.length ≤ 4 * score target sources m := by
  apply Classical.byContradiction
  intro miss
  have lower : ∀ l : List (I → Bool), l ≠ [] →
      (∀ m ∈ l, 4 * score target sources m < sources.length) →
      4*(l.map (score target sources)).sum < l.length * sources.length := by
    intro l
    induction l with
    | nil => exact fun h => False.elim (h rfl)
    | cons m t ih =>
      intro _ h
      have a := h m (by simp)
      rw [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul t.length]
      by_cases e : t = []
      · simpa [e] using a
      · have b := ih e (fun n hn => h n (by simp [hn]))
        omega
  have lt := lower ms ne (fun m hm =>
    Nat.lt_of_not_le fun bad => miss ⟨m,hm,bad⟩)
  exact (Nat.ne_of_lt lt) (total target sources ms fair)

/-- Products of numerators and denominators after setting exact
    coordinates to probability one. -/
def mul : List Nat → Nat
  | [] => 1
  | x::t => x * mul t

theorem productBound (num den : I → Nat) (ls : List I)
    (point : ∀ i ∈ ls, den i ≤ 2 * num i) :
    mul (ls.map den) ≤ 2^ls.length * mul (ls.map num) := by
  induction ls with
  | nil => simp [mul]
  | cons i t ih =>
    have h := Nat.mul_le_mul (point i (by simp)) (ih (fun j hj => point j (by simp [hj])))
    simp only [List.map_cons, mul, List.length_cons, Nat.pow_succ]
    exact Nat.le_trans h (Nat.le_of_eq (by ac_rfl))

#print axioms compare
#print axioms select
#print axioms productBound
end Two.Shattering
