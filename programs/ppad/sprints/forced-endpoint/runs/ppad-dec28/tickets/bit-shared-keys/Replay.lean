import Std

/- A row or a trial test with adaptive reads, unrolled for the proof only.
   K includes the tier and key. V contains the complete signed trial.
   Query answers may determine all remaining keys. -/
namespace JointReplay

inductive Reads (K V R : Type) where
  | done (answer : R)
  | ask (key : K) (next : V → Reads K V R)

variable {K V R T : Type}

def run (f : K → V) : Reads K V R → R × List K
  | .done a => (a, [])
  | .ask k next =>
    let r := run f (next (f k))
    (r.1, k :: r.2)

theorem determined (t : Reads K V R) (f g : K → V)
    (h : ∀ k ∈ (run f t).2, f k = g k) : run f t = run g t := by
  induction t with
  | done => rfl
  | ask k next ih =>
    simp only [run, List.mem_cons] at h
    have head : f k = g k := h k (Or.inl rfl)
    have rest := ih (f k) (fun i hi => h i (Or.inr hi))
    simp only [run, ← head, rest]

/-- A full visit list includes repeated evaluations. Repeated calls to
    the same child expand to the same block of reads at fixed choices. -/
def expand (block : T → List K) (visits : List T) : List K :=
  visits.flatMap block

theorem same_union (block : T → List K) (a b : List T)
    (same : ∀ t, t ∈ a ↔ t ∈ b) (k : K) :
    k ∈ expand block a ↔ k ∈ expand block b := by
  simp only [expand, List.mem_flatMap, same]

variable [DecidableEq K]

def fresh (seen : List K) : List K → List K
  | [] => []
  | k :: ks =>
    if k ∈ seen then fresh seen ks else k :: fresh (k :: seen) ks

theorem count (seen xs : List K) (k : K) :
    (fresh seen xs).count k = if k ∈ xs ∧ k ∉ seen then 1 else 0 := by
  induction xs generalizing seen with
  | nil => simp [fresh]
  | cons a xs ih =>
    by_cases old : a ∈ seen
    · by_cases e : a = k
      · subst a; simp [fresh, old, ih]
      · simp [fresh, old, ih, Ne.symm e]
    · by_cases e : a = k
      · subst a; simp [fresh, old, ih]
      · simp [fresh, old, List.count_cons_of_ne e, ih, Ne.symm e]

theorem reorder (seen xs ys : List K) (same : ∀ k, k ∈ xs ↔ k ∈ ys) :
    (fresh seen xs).Perm (fresh seen ys) := by
  apply List.perm_iff_count.mpr
  intro k
  simp only [count, same]

def signProduct (s : K → Int) : List K → Int
  | [] => 1
  | x :: xs => s x * signProduct s xs

omit [DecidableEq K] in
theorem preserve (s : K → Int) (xs ys : List K) (p : xs.Perm ys) :
    signProduct s xs = signProduct s ys := by
  induction p with
  | nil => rfl
  | cons _ _ ih => simp only [signProduct, ih]
  | swap => simp only [signProduct]; exact Int.mul_left_comm _ _ _
  | trans _ _ h g => exact h.trans g

/-- No oracle access outside the old prefix and the supplied suffix is
    needed, even when the very first query in the mate's test differs.
    The new suffix contains a permutation of the same signed entries. -/
theorem replay (seen : List K) (t u : Reads K V R) (f g : K → V)
    (same : ∀ k, k ∈ (run f t).2 ↔ k ∈ (run f u).2)
    (stored : ∀ k, k ∈ seen ∨ k ∈ fresh seen (run f t).2 → f k = g k) :
    run f u = run g u ∧
      ((fresh seen (run f t).2).map f).Perm ((fresh seen (run g u).2).map g) ∧
      ∀ s : V → Int, signProduct (s ∘ f) (fresh seen (run f t).2) =
        signProduct (s ∘ g) (fresh seen (run g u).2) := by
  have avail (k : K) (hk : k ∈ (run f t).2) : f k = g k := by
    by_cases h : k ∈ seen
    · exact stored k (Or.inl h)
    · apply stored k
      right
      rw [← List.count_pos_iff, count, if_pos ⟨hk, h⟩]
      decide
  have e := determined u f g (fun k hk => avail k ((same k).mpr hk))
  rw [← e]
  have p := reorder seen _ _ same
  have matchKeys (k : K) (h : k ∈ fresh seen (run f t).2) :=
    stored k (Or.inr h)
  refine ⟨rfl, ?_, ?_⟩
  · rw [List.map_congr_left matchKeys]
    exact p.map g
  · intro s
    refine Eq.trans ?_ (preserve (s ∘ g) _ _ p)
    have eq (xs : List K) (good : ∀ k ∈ xs, f k = g k) :
        signProduct (s ∘ f) xs = signProduct (s ∘ g) xs := by
      induction xs with
      | nil => rfl
      | cons k ks ih =>
        simp only [signProduct, Function.comp_apply, good k (by simp),
          ih (fun i hi => good i (List.mem_cons_of_mem k hi))]
    exact eq _ matchKeys

#print axioms determined
#print axioms same_union
#print axioms replay
end JointReplay
