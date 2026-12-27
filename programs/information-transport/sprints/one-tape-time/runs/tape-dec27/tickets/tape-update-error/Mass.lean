import Std

/- Finite truncation of the probability transfer in tiny.md.
   A stopped run uses one toss per transition, ignored or otherwise. -/
namespace Mass

variable {A B D : Type}

def total (w : A → Nat) : List A → Nat
  | [] => 0
  | x :: xs => w x + total w xs

theorem append (w : A → Nat) (xs ys : List A) :
    total w (xs ++ ys) = total w xs + total w ys := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total, ih, Nat.add_assoc]

theorem transfer (w : A → Nat) (v : B → Nat) (send : A → B) (recover : B → A)
    (xs : List A) (ys : List B) (distinct : xs.Nodup)
    (valid : ∀ x ∈ xs, send x ∈ ys ∧ recover (send x) = x ∧ v (send x) = w x) :
    total w xs ≤ total v ys := by
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    rcases List.nodup_cons.mp distinct with ⟨fresh, rest⟩
    rcases valid x (by simp) with ⟨mem, inv, same⟩
    obtain ⟨l, r, rfl, _⟩ := List.eq_append_cons_of_mem mem
    have tail : total w xs ≤ total v (l ++ r) := by
      refine ih _ rest ?_
      intro z hz
      rcases valid z (List.mem_cons_of_mem _ hz) with ⟨m, back, keep⟩
      refine ⟨?_, back, keep⟩
      have ne : send z ≠ send x := by
        intro e
        have eq : z = x := back.symm.trans ((congrArg recover e).trans inv)
        exact fresh (eq ▸ hz)
      simpa [ne] using m
    rw [append] at tail
    rw [total, append, total, same]
    omega

abbrev Run := List Bool
def weight (R : Nat) (r : Run) := 2 ^ (R - r.length)

-- The list for d consists of accepting stopped runs on a single target word.
def outputs (targets : D → List Run) : List D → List (D × Run)
  | [] => []
  | d :: ds => (targets d).map (fun r => (d, r)) ++ outputs targets ds

theorem output_mem (targets : D → List Run) (ds : List D) (d : D) (r : Run)
    (hd : d ∈ ds) (hr : r ∈ targets d) : (d, r) ∈ outputs targets ds := by
  induction ds with
  | nil => simp at hd
  | cons e ds ih =>
    rw [outputs, List.mem_append]
    rcases List.mem_cons.mp hd with h | h
    · subst e
      exact .inl (List.mem_map.mpr ⟨r, hr, rfl⟩)
    · exact .inr (ih h)

theorem aggregate (R K : Nat) (targets : D → List Run) (ds : List D)
    (bound : ∀ d ∈ ds, total (weight R) (targets d) ≤ K) :
    total (fun p => weight R p.2) (outputs targets ds) ≤ ds.length * K := by
  induction ds with
  | nil => simp [total, outputs]
  | cons d ds ih =>
    have tag (ts : List Run) :
        total (fun p : D × Run => weight R p.2) (ts.map (fun r => (d, r))) =
          total (weight R) ts := by
      induction ts with
      | nil => rfl
      | cons t ts ht => simp [total, ht]
    rw [outputs, append, tag, List.length_cons, Nat.succ_mul, Nat.add_comm _ K]
    exact Nat.add_le_add (bound d (by simp)) (ih (fun e he => bound e (by simp [he])))

/-- For runs stopped by time R, weights are cylinder probabilities times
    2^R. A left inverse may need the description in addition to the run.
    No disjointness across different descriptions is assumed. -/
theorem stopped (R K : Nat) (source : List Run) (ds : List D)
    (targets : D → List Run) (encode : Run → D × Run) (decode : D × Run → Run)
    (distinct : source.Nodup)
    (valid : ∀ r ∈ source, (encode r).1 ∈ ds ∧
      (encode r).2 ∈ targets (encode r).1 ∧ decode (encode r) = r ∧
      (encode r).2.length = r.length)
    (bound : ∀ d ∈ ds, total (weight R) (targets d) ≤ K) :
    total (weight R) source ≤ ds.length * K := by
  refine Nat.le_trans (transfer _ _ encode decode _ _ distinct ?_) (aggregate R K targets ds bound)
  intro r hr
  rcases valid r hr with ⟨hd, ht, back, len⟩
  exact ⟨output_mem targets ds _ _ hd ht, back, by simp [weight, len]⟩

#print axioms stopped

end Mass
