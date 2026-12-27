import Unrestricted

/-! Matching upper bound with two addresses. Each entry checks one new bit.
All previous histories retaining the same last address share the next entry. -/

namespace MergeCharge.Line.Scan

abbrev Entry (n : ℕ) := Option (Fin n × Bool)
abbrev Gate (n : ℕ) := Entry n × Option Bool
abbrev Answer (n : ℕ) := Edge n Bool
abbrev Node (n : ℕ) := Gate n ⊕ Answer n

variable {n : ℕ}

def index : Entry n → Fin (n+1)
  | none => ⟨0,by omega⟩
  | some (i,_) => i.succ

def prevRow : Entry n → Row n Bool → Prop
  | none,_ => True
  | some (i,x), a => a i.castSucc = x

def prevCol : Entry n → Table n Bool → Prop
  | none,_ => True
  | some (i,x), b => b i.castSucc x = true

def rows : Node n → Row n Bool → Prop
  | .inl (s,d),a => prevRow s a ∧ ∀ x, d = some x → a (index s) = x
  | .inr e,a => ∀ j, side (pos e) j → a j = addr e j

def cols : Node n → Table n Bool → Prop
  | .inl (s,_),b => prevCol s b
  | .inr e,b => ∀ j, side (pos e) j → b j (addr e j) = before (pos e) j

def rank : Node n → ℕ
  | .inl (s,d) => 2*(n - (index s).val) + (if d.isSome then 1 else 2)
  | .inr _ => 0

def frame (n : ℕ) : Frame (Gate n) (Answer n) (Row n Bool) (Table n Bool) where
  mem := fun v a b => rows v a ∧ cols v b
  rk := rank
  cross := fun _ _ _ _ _ h g => ⟨h.1,g.2⟩

theorem valid : Valid (frame n) pos := by
  intro e a b h
  refine ⟨pos_le e,?_⟩
  intro j hj
  have r : a j = addr e j := h.1 _ hj
  rw [r]
  exact h.2 _ hj

def dropAt : Entry n → Bool → Answer n
  | none,x => .inl x
  | some (i,y),x => .inr (.inr (i,y,x))

def advance (i : Fin (n+1)) (x : Bool) : Node n :=
  if h : i.val < n then .inl (some (⟨i.val,h⟩,x),none)
  else .inr (.inr (.inl x))

def next : Gate n → Bool → Node n
  | (s,none),x => .inl (s,some x)
  | (s,some x),false => .inr (dropAt s x)
  | (s,some x),true => advance (index s) x

theorem down (g : Gate n) (q : Bool) : rank (next g q) < rank (Sum.inl g) := by
  rcases g with ⟨s,_|x⟩
  · simp [next,rank]
  cases q
  · simp [next,rank]
  · simp only [next,advance]
    split
    · change 2*(n - ((index s).val + 1)) + 2 < 2*(n - (index s).val) + 1
      omega
    · simp [rank]

theorem drop_ok (s : Entry n) (x : Bool) (a : Row n Bool) (b : Table n Bool)
    (r : prevRow s a) (c : prevCol s b) (pick : a (index s) = x)
    (zero : b (index s) x = false) :
    (frame n).mem (.inr (dropAt s x)) a b := by
  cases s with
  | none =>
    constructor <;> intro j hj
    · have eq : j = index (n:=n) none := by
        apply Fin.ext
        simp only [side,pos,dropAt,index] at hj ⊢
        omega
      rw [eq]; exact pick
    · have eq : j = index (n:=n) none := by
        apply Fin.ext
        simp only [side,pos,dropAt,index] at hj ⊢
        omega
      rw [eq]; exact zero
  | some s =>
    rcases s with ⟨i,y⟩
    have endpoints : ∀ j, side (pos (dropAt (some (i,y)) x)) j →
        j = i.castSucc ∨ j = i.succ := by
      intro j h
      simp only [side,pos,dropAt] at h
      rcases h with h|h
      · exact Or.inr (Fin.ext h)
      · exact Or.inl (Fin.ext (Nat.succ.inj h))
    constructor
    · intro j hj
      rcases endpoints j hj with rfl | rfl
      · simpa [addr,dropAt] using (show a i.castSucc = y from r)
      · simpa [addr,dropAt] using (show a i.succ = x from pick)
    · intro j hj
      rcases endpoints j hj with rfl | rfl
      · simpa [addr,dropAt,before,pos] using (show b i.castSucc y = true from c)
      · simpa [addr,dropAt,before,pos] using (show b i.succ x = false from zero)

theorem advance_ok (i : Fin (n+1)) (x : Bool) (a : Row n Bool) (b : Table n Bool)
    (pick : a i = x) (one : b i x = true) :
    (frame n).mem (advance i x) a b := by
  unfold advance
  split
  · exact ⟨⟨pick,by simp⟩,one⟩
  · have last : i.val = n := by omega
    have eq : ∀ j : Fin (n+1), side (n+1) j → j = i := by
      intro j h; apply Fin.ext; unfold side at h; omega
    constructor
    · intro j hj; rw [eq j hj]; exact pick
    · intro j hj; rw [eq j hj]; simpa [pos,addr,before,last] using one

def routing (n : ℕ) : Routing (frame n) where
  root := .inl (none,none)
  child := next
  down := down
  full := fun _ _ => ⟨⟨trivial,by simp⟩,trivial⟩
  cover := by
    rintro ⟨s,_|x⟩ a b h
    · refine ⟨a (index s),⟨h.1.1,?_⟩,h.2⟩
      intro y e
      exact Option.some.inj e
    · have pick := h.1.2 x rfl
      cases bit : b (index s) x with
      | false => exact ⟨false,drop_ok s x a b h.1.1 h.2 pick bit⟩
      | true => exact ⟨true,advance_ok (index s) x a b pick bit⟩

theorem size (n : ℕ) :
    Fintype.card (Node n) + 3 = 10*(n+1) ∧ Fintype.card (Answer n) = 4*(n+1) := by
  simp only [Node,Gate,Answer,Edge,Entry,Fintype.card_sum,Fintype.card_prod,
    Fintype.card_option,Fintype.card_bool,Fintype.card_fin]
  omega

/-- With n+1 real positions, the minimum is 10*(n+1)-3, counting all
physical nodes. Every graph attaining it has 4*(n+1) sinks. -/
theorem optimal (n : ℕ) :
    (Nonempty (Routing (frame n)) ∧ Valid (frame n) pos ∧
      Fintype.card (Node n) + 3 = 10*(n+1)) ∧
    ∀ {J T : Type} [Fintype J] [Fintype T]
      {F : Frame J T (Row n Bool) (Table n Bool)} {label : T → ℕ},
      Routing F → Valid F label →
      Fintype.card (Node n) ≤ Fintype.card (J ⊕ T) ∧
      (Fintype.card (Node n) = Fintype.card (J ⊕ T) → Fintype.card T = 4*(n+1)) := by
  have eq := (size n).1
  refine ⟨⟨⟨routing n⟩,valid,eq⟩,?_⟩
  intro J T _ _ F lab A ok
  have low := unrestricted_binary A ok Fintype.card_bool
  omega

#print axioms MergeCharge.Line.Scan.optimal

end MergeCharge.Line.Scan
