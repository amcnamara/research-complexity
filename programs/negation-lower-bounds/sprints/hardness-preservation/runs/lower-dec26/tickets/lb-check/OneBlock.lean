import Std

/- Exact synthesis on one block. Only internal nodes are charged. -/
namespace OneBlock

abbrev Cube (b : Nat) := Fin b → Bool

def Increasing {b : Nat} (f : Cube b → Bool) : Prop :=
  ∀ x y, (∀ i, x i = true → y i = true) → f x = true → f y = true

inductive Formula (n : Nat)
  | const (v : Bool)
  | input (i : Fin n)
  | conj (l r : Formula n)
  | disj (l r : Formula n)

def Formula.eval {n : Nat} (x : Cube n) : Formula n → Bool
  | .const v => v
  | .input i => x i
  | .conj l r => l.eval x && r.eval x
  | .disj l r => l.eval x || r.eval x

def Formula.cost {n : Nat} : Formula n → Nat
  | .const _ | .input _ => 0
  | .conj l r | .disj l r => l.cost + r.cost + 1

def prepend {b : Nat} (v : Bool) (z : Cube b) : Cube (b + 1) :=
  Fin.cases (motive := fun _ => Bool) v z

theorem restrict {b : Nat} {f : Cube (b + 1) → Bool} (hf : Increasing f) (v : Bool) :
    Increasing (fun z => f (prepend v z)) := by
  intro z w h
  apply hf
  intro i
  cases i using Fin.cases with
  | zero => exact fun a => a
  | succ j => exact h j

theorem split {b : Nat} {f : Cube (b + 1) → Bool} (hf : Increasing f)
    (v : Bool) (z : Cube b) :
    (f (prepend false z) || (v && f (prepend true z))) = f (prepend v z) := by
  have h : f (prepend false z) = true → f (prepend true z) = true := by
    apply hf
    intro i
    cases i using Fin.cases with
    | zero => exact fun _ => rfl
    | succ j => exact fun a => a
  cases v with
  | false => simp
  | true =>
    cases he : f (prepend false z) with
    | false => simp
    | true => simp [h he]

/-- The same tree computes the output on all ambient inputs. -/
theorem synthesize {n b : Nat} (f : Cube b → Bool) (hf : Increasing f)
    (wire : Fin b → Fin n) :
    ∃ t : Formula n, t.cost + 2 = 2 * 2^b ∧ ∀ x, t.eval x = f (x ∘ wire) := by
  induction b with
  | zero =>
    refine ⟨.const (f Fin.elim0), rfl, ?_⟩
    intro x
    exact congrArg f (funext fun i => Fin.elim0 i)
  | succ b ih =>
    let tail := fun j : Fin b => wire j.succ
    obtain ⟨l, cl, el⟩ := ih _ (restrict hf false) tail
    obtain ⟨r, cr, er⟩ := ih _ (restrict hf true) tail
    refine ⟨.disj l (.conj (.input (wire 0)) r), ?_, ?_⟩
    · simp only [Formula.cost, Nat.pow_succ]
      omega
    · intro x
      have rebuild : prepend (x (wire 0)) (x ∘ tail) = x ∘ wire := by
        funext i
        cases i using Fin.cases <;> rfl
      simp only [Formula.eval, el, er, split hf, rebuild]

/-- The real logarithmic hypothesis enters through its integer consequence
    with d the ceiling of 2^C. Packing is needed only in the first inequality. -/
theorem ceiling {n b q d : Nat} (pack : b * 2^q ≤ n) (budget : 2^n ≤ n^(d * 2^q))
    (f : Cube b → Bool) (hf : Increasing f) (wire : Fin b → Fin n) :
    ∃ t : Formula n, t.cost + 2 ≤ 2 * n^d ∧ ∀ x, t.eval x = f (x ∘ wire) := by
  have h := Nat.le_trans (Nat.pow_le_pow_right (by decide : 0 < 2) pack) budget
  rw [Nat.pow_mul, Nat.pow_mul n] at h
  have size : 2^b ≤ n^d := by
    apply Nat.le_of_not_gt
    intro hgt
    exact Nat.not_lt_of_le h (Nat.pow_lt_pow_left hgt (Nat.ne_of_gt (Nat.pow_pos (by decide))))
  obtain ⟨t, cost, eval⟩ := synthesize f hf wire
  exact ⟨t, cost ▸ Nat.mul_le_mul_left 2 size, eval⟩

#print axioms synthesize
#print axioms ceiling

end OneBlock
