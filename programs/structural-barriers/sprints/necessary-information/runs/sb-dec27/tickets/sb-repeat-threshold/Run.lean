import Circuit

/-! Verification on actual inputs. The complete remaining table suffix
is included in the invariant, even for a node strictly inside the tree. -/
namespace Threshold.Tree
open Input

def tailPairs (s : ℕ) : ℕ → Trace
  | 0 => []
  | t+1 => (s,false) :: (s,true) :: tailPairs (s+1) t

lemma tail_length (s t : ℕ) : (tailPairs s t).length = 2*t := by
  induction t generalizing s with
  | zero => rfl
  | succ t ih => rw [tailPairs,List.length_cons,List.length_cons,ih]; omega

lemma tail_covers (s t : ℕ) : covers (tailPairs s t) s t := by
  induction t generalizing s with
  | zero => intro j lo hi; omega
  | succ t ih =>
    intro j lo hi b
    by_cases e : j = s
    · subst j
      cases b <;> simp [tailPairs]
    exact List.mem_cons_of_mem _ (List.mem_cons_of_mem _ (ih _ j (by omega) (by omega) b))

lemma run_discard (y : Input) (s t : ℕ) (u : Tree) :
    (discard s t u).run y = before (tailPairs s t) [] (u.run y) := by
  induction t generalizing s with
  | zero => rfl
  | succ t ih =>
    rw [discard,skip,skip,run,run,ih]
    rfl

lemma run_rescue (y : Input) (h s l d t : ℕ) :
    (rescue h s l d t).run y =
      before (tailPairs (s+d) t ++ y.probes s false false true d) []
        ((finish h (l + y.digit s false false d * 2^t) false).run y) := by
  rw [rescue,run_discard,run_start]
  simp [before]

def checks (y : Input) (s d : ℕ) :=
  y.probes s false false false d ++ y.probes s false true false d

def enter (y : Input) (s d l t : ℕ) := l + y.digit s false false d * 2^t

lemma run_branch (y : Input) (h s l d t : ℕ) (kids : ℕ → Tree) [Decidable (y.agree s d)] :
    (branch h s l d t kids).run y =
      before (checks y s d) (List.range' l (y.digit s false false d * 2^t)).reverse
        (if y.agree s d then (kids (y.index s d)).run y else (rescue h s l d t).run y) := by
  rw [branch,run_start,down,run_scan,decoder,run_start]
  by_cases a : y.agree s d
  · rw [if_pos a,if_pos ((y.detect s d false).mpr a),y.recover _ _ _ true a]
    simp [checks,before]
  rw [if_neg a,if_neg (mt (y.detect s d false).mp a)]
  simp [checks,before]

lemma combine {h l m : ℕ} (bound : l+m ≤ h) {cs : List ℕ}
    (perm : cs.Perm (List.range' (l+m) (h-(l+m)))) :
    ((List.range' l m).reverse ++ cs).Perm (List.range' l (h-l)) := by
  refine ((List.reverse_perm _).append perm).trans ?_
  rw [List.range'_append_1,show m+(h-(l+m)) = h-l by omega]

lemma extent (y : Input) (h s l d t : ℕ) (within : l + 2^(d+t) ≤ h) :
    l + y.digit s false false d * 2^t + 2^t ≤ h := by
  rw [pow_add] at within
  have a := Nat.mul_le_mul_right (2^t) (y.digit_lt s d false false)
  rw [Nat.succ_mul] at a
  omega

lemma checks_length (y : Input) (s d : ℕ) : (checks y s d).length = 2*d := by
  simp [checks,probe_length,two_mul]

structure Correct (y : Input) (h s l n b : ℕ) (z : Log) : Prop where
  length : z.addr.length ≤ 2*n + 2*b
  coverage : covers z.addr s n
  cells : z.cells.Perm (List.range' l (h-l))
  value : z.out = true ↔ y.agree s n ∧ y.table (l + y.index s n) = true

theorem correct (y : Input) (h s l b : ℕ) (ds : List ℕ)
    (small : ∀ d ∈ ds, d ≤ b) (within : l + 2^ds.sum ≤ h) :
    Correct y h s l ds.sum b ((block h s l ds).run y) := by
  classical
  induction ds generalizing s l with
  | nil =>
    simp only [List.sum_nil,pow_zero] at within
    rw [block,run,run_finish,List.sum_nil]
    constructor
    · simp [before]
    · intro j lo hi; omega
    · change (l :: List.range' (l+1) (h-(l+1))).Perm _
      rw [show h-l = h-(l+1)+1 by omega,List.range'_succ]
    · have a : y.agree s 0 := by intro j lo hi; omega
      simp [before,index,a]
  | cons d ds ih =>
    have db : d ≤ b := small _ List.mem_cons_self
    rw [List.sum_cons] at within
    have le := extent y h s l d ds.sum within
    rw [block,run_branch,List.sum_cons]
    by_cases a : y.agree s d
    · rw [if_pos a]
      rw [y.recover s d false false a] at le
      have rec := ih (s+d) (l+y.index s d*2^ds.sum)
        (fun j hj => small j (List.mem_cons_of_mem _ hj)) le
      constructor
      · simp only [before,List.length_append,checks_length]
        have := rec.length
        omega
      · intro j lo hi v
        apply List.mem_append.mpr
        by_cases lt : j < s+d
        · exact Or.inl (y.cover_success _ _ false a j lo lt v)
        exact Or.inr (rec.coverage j (by omega) (by omega) v)
      · rw [y.recover s d false false a]
        exact combine ((Nat.le_add_right _ _).trans le) rec.cells
      · simp only [before,rec.value,agree_split,a,true_and,index_split,Nat.add_assoc]
    rw [if_neg a,run_rescue,run_finish]
    constructor
    · simp only [before,List.length_append,List.length_nil,checks_length,
        tail_length,probe_length,if_true]
      omega
    · intro j lo hi v
      apply List.mem_append.mpr
      right
      apply List.mem_append.mpr
      left
      apply List.mem_append.mpr
      by_cases lt : j < s+d
      · exact Or.inr (y.cover_replay s d false j lo lt v)
      exact Or.inl (tail_covers (s+d) ds.sum j (by omega) (by omega) v)
    · simp only [before,List.nil_append]
      exact combine ((Nat.le_add_right _ _).trans le) (List.Perm.refl _)
    · simp [before,agree_split,a]

theorem run_program (y : Input) (ds : List ℕ) (b : ℕ) (small : ∀ d ∈ ds, d ≤ b) :
    Correct y (2^ds.sum) 0 0 ds.sum b ((program ds).run y) :=
  correct y _ _ _ _ _ small (by omega)

#print axioms run_branch
#print axioms run_program
end Threshold.Tree
