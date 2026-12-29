import Std

/- Counts and semantic interfaces of the two routing stages.
   Independent of a particular expander family. -/
namespace PackedRead

def occupied (n : Nat) := if n = 0 then 0 else 1
def collided (n : Nat) := if n ≤ 1 then 0 else n

theorem bucket_loss (loads : List Nat) :
    (loads.map collided).sum + 2 * (loads.map occupied).sum ≤ 2 * loads.sum := by
  induction loads with
  | nil => simp
  | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons]
      unfold collided occupied at *
      split <;> split <;> omega

theorem peeling (loads : List Nat) (arcs deficit leftOver degree : Nat)
    (ha : loads.sum = arcs)
    (he : arcs ≤ (loads.map occupied).sum + deficit)
    (hl : leftOver * degree ≤ (loads.map collided).sum) :
    leftOver * degree ≤ 2 * deficit := by
  have bound := bucket_loss loads
  omega

/-- A success may occur even when the guess is below the true load.
    No monotonicity of the success flags is assumed. -/
structure Trial (width radix : Nat) where
  count : Nat
  guess : Nat
  positive : 1 ≤ guess
  maximum : guess ≤ radix
  passes : Nat → Prop
  sufficient : ∀ j, 1 ≤ j → j ≤ radix → count ≤ j * width → passes j
  accepted : passes guess
  earlier : ∀ j, 1 ≤ j → j < guess → ¬ passes j

variable {w r : Nat}

theorem minimal (a : Trial w r) : a.guess * w ≤ a.count + w := by
  have pos := a.positive
  have top := a.maximum
  by_cases h : a.guess = 1
  · simp [h]
  have strict : (a.guess - 1) * w < a.count := by
    apply Nat.lt_of_not_ge
    intro hn
    exact a.earlier (a.guess - 1) (by omega) (by omega)
      (a.sufficient _ (by omega) (by omega) (by omega))
  calc
    a.guess * w = ((a.guess - 1) + 1) * w := by
      rw [Nat.sub_add_cancel pos]
    _ ≤ a.count + w := by rw [Nat.add_mul, Nat.one_mul]; omega

theorem guess_cost (rows : List (Trial w r)) :
    (rows.map Trial.guess).sum * w ≤
    (rows.map Trial.count).sum + rows.length * w := by
  induction rows with
  | nil => simp
  | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
      have step := minimal x
      omega

theorem allocation (rows : List (Trial w r)) (hw : 0 < w)
    (len : rows.length = r) (supply : (rows.map Trial.count).sum ≤ r * w) :
    (rows.map Trial.guess).sum ≤ 2 * r := by
  have h := guess_cost rows
  rw [len] at h
  apply Nat.le_of_mul_le_mul_right _ hw
  rw [Nat.mul_assoc]
  omega

/- A request travels to a (row, chunk, offset) and then the whole chunk
   travels to one child. Its offset is unchanged on the second leg. -/
section
variable {I Row Chunk Offset Child Column : Type}

def answer (data : Row → Column → Bool) (row : Row)
    (ask : I → Row × Column) (p : Option I) : Bool :=
  match p with
  | none => false
  | some i => data row (ask i).2

theorem roundTrip (data : Row → Column → Bool) (ask : I → Row × Column)
    (first : I → Chunk × Offset) (rowOf : Chunk → Row)
    (contents : Chunk → Offset → Option I)
    (second : Chunk → Child) (owner : Child → Option Chunk)
    (reply : Child → Offset → Bool)
    (childOK : ∀ u c, owner u = some c → ∀ b,
      reply u b = answer data (rowOf c) ask (contents c b))
    (i : I) (hr : rowOf (first i).1 = (ask i).1)
    (hf : contents (first i).1 (first i).2 = some i)
    (hs : owner (second (first i).1) = some (first i).1) :
    reply (second (first i).1) (first i).2 = data (ask i).1 (ask i).2 := by
  rw [childOK _ _ hs, hr, hf]
  rfl

end
#print axioms peeling
#print axioms allocation
#print axioms roundTrip
end PackedRead
