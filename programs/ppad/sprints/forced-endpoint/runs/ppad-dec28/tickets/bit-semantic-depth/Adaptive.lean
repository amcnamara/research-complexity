import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Ring

/-! Adaptive hidden-row experiment. Ordinary row indices are 0,...,n-1 and
the seed is n. A single probe even gets two bits, using arbitrary masks for
data, time and the successor threshold. The predecessor returns its mismatch
flag directly. Entries are stored newest first. -/
namespace HiddenRows
open Finset

structure Q where
  row : Nat
  data : Nat → Bool
  time : Nat → Bool
  gate : Nat → Bool

structure Entry where
  row : Nat
  spare : Nat
  early : Nat
  late : Nat

abbrev Log := List Q
abbrev Chain := List Entry

def parent (n : Nat) : Chain → Nat
  | [] => n
  | e::_ => e.row

def birth : Chain → Nat
  | [] => 2
  | e::_ => e.late

def used : Chain → Finset Nat
  | [] => ∅
  | e::x => insert e.row (insert e.spare (used x))

def legal (n : Nat) : Chain → Prop
  | [] => True
  | e::x => legal n x ∧ e.row < n ∧ e.spare < n ∧ e.row ≠ e.spare ∧
      e.row ∉ used x ∧ e.spare ∉ used x ∧ 1 ≤ e.early ∧ e.early < e.late ∧
      birth x < e.late ∧ e.late ≤ n+2

def reply (n : Nat) (q : Q) : Chain → Bool × Bool
  | [] => (false,false)
  | e::x => if q.row = e.row then
        ((q.data (parent n x) ^^ q.data e.spare) && q.gate e.late,
         q.time e.early ^^ q.time e.late)
      else reply n q x

def same (n : Nat) (l : Log) (x y : Chain) :=
  ∀ q ∈ l, reply n q x = reply n q y

-- The current legal completion can change provided all recorded replies agree.
def survives (n : Nat) : Nat → Log → Chain → Prop
  | 0, l, x => ∃ y, legal n y ∧ same n l x y ∧ x.length % 2 ≠ y.length % 2
  | k+1, l, x => ∀ q, ∃ y, legal n y ∧ same n l x y ∧ survives n k (q::l) y

theorem batch {n b r : Nat} (pos : 0 < b) (l : Log) (x y : Chain)
    (hy : legal n y) (eq : same n l x y)
    (next : ∀ qs : Log, qs.length = b → survives n r (qs ++ l) y) :
    survives n (r+b) l x := by
  induction b generalizing l x with
  | zero => omega
  | succ b ih =>
    rw [← Nat.add_assoc, survives]
    intro q
    refine ⟨y, hy, eq, ?_⟩
    by_cases z : b = 0
    · subst b
      simpa using next [q] rfl
    · apply ih (by omega) (q::l) y (fun _ _ => rfl)
      intro qs len
      simpa [List.append_assoc] using next (qs ++ [q]) (by simp [len])

def cost (i : Nat) : Log → Nat
  | [] => 0
  | q::l => cost i l + if q.row = i then 1 else 0

def code (f : Q → Nat → Bool) (i p : Nat) : Log → Nat
  | [] => 0
  | q::l => if q.row = i then 2*code f i p l + (f q p).toNat else code f i p l

theorem small (f : Q → Nat → Bool) (i p : Nat) (l : Log) :
    code f i p l < 2^(cost i l) := by
  induction l with
  | nil => simp [code, cost]
  | cons q l ih =>
    by_cases e : q.row = i
    · simp only [cost, code, if_pos e, Nat.pow_succ]
      cases f q p <;> simp <;> omega
    · simpa [code, cost, e] using ih

theorem signature {f : Q → Nat → Bool} {i p a : Nat} {l : Log}
    (equal : code f i p l = code f i a l) (q : Q) (mem : q ∈ l) (row : q.row = i) :
    f q p = f q a := by
  induction l with
  | nil => simp at mem
  | cons w l ih =>
    by_cases e : w.row = i
    · simp only [code, if_pos e] at equal
      have h : code f i p l = code f i a l ∧ f w p = f w a := by
        cases hp : f w p <;> cases ha : f w a <;> simp [hp,ha] at equal ⊢ <;> omega
      rcases List.mem_cons.mp mem with rfl | tail
      · exact h.2
      · exact ih h.1 tail
    · simp only [code, if_neg e] at equal
      exact ih equal ((List.mem_cons.mp mem).resolve_left (by intro h; subst w; contradiction))

theorem inactive (n : Nat) (q : Q) (x : Chain) (free : q.row ∉ used x) :
    reply n q x = (false,false) := by
  induction x with
  | nil => rfl
  | cons e x ih =>
    simp only [used, mem_insert, not_or] at free
    rw [reply, if_neg free.1, ih free.2.2]

theorem appendSame {n : Nat} {l : Log} {x : Chain} {e : Entry}
    (free : e.row ∉ used x)
    (data : code Q.data e.row (parent n x) l = code Q.data e.row e.spare l)
    (time : code Q.time e.row e.early l = code Q.time e.row e.late l) :
    same n l x (e::x) := by
  intro q h
  by_cases row : q.row = e.row
  · rw [inactive n q x (row.symm ▸ free), reply, if_pos row, signature data q h row,
      signature time q h row]
    simp
  · rw [reply, if_neg row]

theorem accounting (l : Log) (s : Finset Nat) : (∑ i ∈ s, cost i l) ≤ l.length := by
  induction l with
  | nil => simp [cost]
  | cons q l ih =>
    simp only [cost, sum_add_distrib, List.length_cons]
    rw [sum_ite_eq s q.row (fun _ => 1)]
    split <;> omega

def light (k n : Nat) (l : Log) := (range n).filter fun i => cost i l ≤ k

theorem manyLight {b k n : Nat} (l : Log) (budget : l.length ≤ k*b) :
    n ≤ (light k n l).card + b := by
  let H := (range n) \ light k n l
  have cap : H.card * (k+1) ≤ k*b := by
    have le := sum_le_sum (s := H) (f := fun _ => k+1) (g := fun i => cost i l)
      (by
        intro i hi
        obtain ⟨mem,out⟩ := mem_sdiff.mp hi
        exact Nat.lt_of_not_ge (fun h => out (mem_filter.mpr ⟨mem,h⟩)))
    rw [sum_const] at le
    exact le.trans ((accounting l H).trans budget)
  have bound : H.card ≤ b := by
    apply Nat.le_of_mul_le_mul_left (c := k+1) _ (by omega)
    rw [Nat.mul_comm _ H.card, Nat.succ_mul]
    omega
  have sub := le_card_sdiff (light k n l) (range n)
  rw [card_range] at sub
  change ((range n) \ light k n l).card ≤ b at bound
  omega

def cls (n : Nat) (l : Log) (i p : Nat) : Finset Nat :=
  (range n).filter (fun a => code Q.data i p l = code Q.data i a l)

theorem badRow {k n i : Nat} {l : Log} (low : cost i l ≤ k)
    (U : Finset Nat) (sub : U ⊆ range n) :
    (U.filter fun p => (cls n l i p).card ≤ 2*k+3).card ≤ (2*k+3)*2^k := by
  have maps : ∀ p ∈ U.filter (fun p => (cls n l i p).card ≤ 2*k+3),
      code Q.data i p l ∈ range (2^k) :=
    fun p _ => mem_range.mpr ((small Q.data i p l).trans_le
      (Nat.pow_le_pow_right (by decide) low))
  rw [← card_range (2^k)]
  refine card_le_mul_card_image_of_maps_to (f := fun p => code Q.data i p l)
    maps (2*k+3) ?_
  intro z _
  let F := (U.filter fun p => (cls n l i p).card ≤ 2*k+3).filter
    fun p => code Q.data i p l = z
  change F.card ≤ 2*k+3
  by_cases empty : F = ∅
  · rw [empty]; simp
  obtain ⟨p,hp⟩ := nonempty_iff_ne_empty.mpr empty
  obtain ⟨ok,eq⟩ := mem_filter.mp hp
  refine (card_le_card (t := cls n l i p) ?_).trans (mem_filter.mp ok).2
  intro a ha
  obtain ⟨ha',ea⟩ := mem_filter.mp ha
  exact mem_filter.mpr ⟨sub (mem_filter.mp ha').1, eq.trans ea.symm⟩

structure Size (k n b : Nat) : Prop where
  rows : n = 8*b
  room : 2*k+2 ≤ b
  sparse : n*((2*k+3)*2^k) < b*b
  windows : (k+1)*(2^k+1) ≤ n

-- Double-count bad incidences even when U depends on the entire log.
theorem viable {k n b : Nat} (size : Size k n b) {l : Log}
    (U : Finset Nat) (sub : U ⊆ range n) (many : b ≤ U.card) :
    ∃ p ∈ U, ((light k n l).filter (fun i => (cls n l i p).card ≤ 2*k+3)).card < b := by
  by_contra no
  let B := fun i p => (cls n l i p).card ≤ 2*k+3
  have count : (∑ p ∈ U, ((light k n l).filter (fun i => B i p)).card) =
      ∑ i ∈ light k n l, (U.filter (fun p => B i p)).card := by
    simp only [card_filter]
    exact sum_comm
  have above := sum_le_sum (s := U) (f := fun _ => b)
    (g := fun p => ((light k n l).filter (fun i => B i p)).card)
    (fun p hp => Nat.le_of_not_gt (fun lt => no ⟨p,hp,lt⟩))
  rw [count, sum_const] at above
  have below := sum_le_sum (s := light k n l)
    (f := fun i => (U.filter (fun p => B i p)).card) (g := fun _ => (2*k+3)*2^k)
    (fun i hi => badRow (l := l) (i := i) (k := k) (mem_filter.mp hi).2 U sub)
  rw [sum_const] at below
  have card : (light k n l).card ≤ n := (card_filter_le _ _).trans (by simp)
  exact (Nat.not_le_of_lt size.sparse) ((Nat.mul_le_mul_right b many).trans
    (above.trans (below.trans (Nat.mul_le_mul_right _ card))))

theorem unaffected (l qs : Log) (i : Nat) (untouched : i ∉ qs.map Q.row) :
    cost i (qs ++ l) = cost i l ∧
    ∀ f p, code f i p (qs ++ l) = code f i p l := by
  induction qs with
  | nil => exact ⟨rfl, fun _ _ => rfl⟩
  | cons q qs ih =>
    simp only [List.map_cons, List.mem_cons, not_or] at untouched
    obtain ⟨hc,hd⟩ := ih untouched.2
    simp [cost, code, Ne.symm untouched.1, hc, hd]

theorem usedBound (x : Chain) : (used x).card ≤ 2*x.length := by
  induction x with
  | nil => simp [used]
  | cons e x ih =>
    have o := card_insert_le e.row (insert e.spare (used x))
    have a := card_insert_le e.spare (used x)
    rw [used, List.length_cons]
    omega

def available (k n b : Nat) (l : Log) (x : Chain) :=
  ∃ U : Finset Nat, U ⊆ range n ∧ b ≤ U.card ∧
    ∀ i ∈ U, i ∉ used x ∧ cost i l ≤ k ∧ 2*k+3 < (cls n l i (parent n x)).card

theorem retain {k n b : Nat} (size : Size k n b) {l : Log} (budget : l.length ≤ k*b)
    {y : Chain} (short : y.length ≤ k+1)
    (good : ((light k n l).filter (fun i => (cls n l i (parent n y)).card ≤ 2*k+3)).card < b)
    (qs : Log) (len : qs.length = b) : available k n b (qs ++ l) y := by
  let bad := (light k n l).filter fun i => (cls n l i (parent n y)).card ≤ 2*k+3
  let seen := (qs.map Q.row).toFinset
  let remove := bad ∪ seen ∪ used y
  have seenBound : seen.card ≤ b := by
    refine (List.toFinset_card_le _).trans ?_
    simp [len]
  have removed : remove.card ≤ 3*b := by
    have h₁ := card_union_le bad seen
    have h₂ := card_union_le (bad ∪ seen) (used y)
    have hu := usedBound y
    have hr := size.room
    change bad.card < b at good
    unfold remove
    omega
  refine ⟨light k n l \ remove, ?_, ?_, ?_⟩
  · intro i hi
    exact (mem_filter.mp (mem_sdiff.mp hi).1).1
  · have hr := size.rows
    have num := manyLight (n := n) l budget
    have card := le_card_sdiff remove (light k n l)
    omega
  · intro i hi
    obtain ⟨hl,hr⟩ := mem_sdiff.mp hi
    simp only [remove, mem_union, not_or] at hr
    have before : 2*k+3 < (cls n l i (parent n y)).card :=
      Nat.lt_of_not_ge (fun h => hr.1.1 (mem_filter.mpr ⟨hl,h⟩))
    have unt : i ∉ qs.map Q.row := fun h => hr.1.2 (List.mem_toFinset.mpr h)
    obtain ⟨hc,hd⟩ := unaffected l qs i unt
    refine ⟨hr.2, hc.symm ▸ (mem_filter.mp hl).2, ?_⟩
    simpa only [cls,hd] using before

theorem timePair {k n b i j : Nat} (size : Size k n b) (hj : j ≤ k)
    (l : Log) (low : cost i l ≤ k) :
    ∃ d u, 2 + j*(2^k+1) < d ∧ d < u ∧ u ≤ 2 + (j+1)*(2^k+1) ∧
      u ≤ n+2 ∧ code Q.time i d l = code Q.time i u l := by
  let W := Ico (3 + j*(2^k+1)) (3 + (j+1)*(2^k+1))
  have more : (range (2^k)).card < W.card := by
    unfold W
    rw [card_range, Nat.card_Ico, Nat.succ_mul]
    omega
  obtain ⟨d,hd,u,hu,ne,eq⟩ := exists_ne_map_eq_of_card_lt_of_maps_to more
    (f := fun p => code Q.time i p l)
    (fun p _ => mem_range.mpr ((small Q.time i p l).trans_le
      (Nat.pow_le_pow_right (by decide) low)))
  have last : (j+1)*(2^k+1) ≤ n :=
    (Nat.mul_le_mul_right (2^k+1) (Nat.succ_le_succ hj)).trans size.windows
  obtain ⟨dl,dh⟩ := mem_Ico.mp hd
  obtain ⟨ul,uh⟩ := mem_Ico.mp hu
  rcases lt_or_gt_of_ne ne with h | h
  · exact ⟨d,u,by omega,h,by omega,by omega,eq⟩
  · exact ⟨u,d,by omega,h,by omega,by omega,eq.symm⟩

theorem extend {k n b : Nat} (size : Size k n b) {x : Chain} {l : Log}
    (hx : legal n x) (short : x.length ≤ k)
    (time : birth x ≤ 2+x.length*(2^k+1)) (ready : available k n b l x) :
    ∃ y, legal n y ∧ same n l x y ∧ y.length = x.length+1 ∧
      birth y ≤ 2+y.length*(2^k+1) ∧
      ((light k n l).filter (fun i => (cls n l i (parent n y)).card ≤ 2*k+3)).card < b := by
  obtain ⟨U,sub,many,info⟩ := ready
  obtain ⟨i,hi,good⟩ := viable (l := l) size U sub many
  obtain ⟨free,low,rich⟩ := info i hi
  have excluded := card_insert_le i (used x)
  have total := usedBound x
  obtain ⟨a,ha⟩ := card_pos.mp (Nat.lt_of_lt_of_le (by omega)
    (le_card_sdiff (insert i (used x)) (cls n l i (parent n x))))
  obtain ⟨aCell,aFree⟩ := mem_sdiff.mp ha
  obtain ⟨aRow,aEq⟩ := mem_filter.mp aCell
  simp only [mem_insert, not_or] at aFree
  obtain ⟨d,u,dl,du,uh,cap,eq⟩ := timePair size short l low
  let e : Entry := ⟨i,a,d,u⟩
  have ok : legal n (e::x) := ⟨hx, mem_range.mp (sub hi), mem_range.mp aRow,
    Ne.symm aFree.1,free,aFree.2,show 1 ≤ d by omega,du,show birth x < u by omega,cap⟩
  exact ⟨e::x,ok,appendSame free aEq eq,rfl,uh,good⟩

theorem play {k n b : Nat} (size : Size k n b) (r : Nat)
    {l : Log} {x : Chain} (hx : legal n x)
    (rounds : x.length + r = k) (spent : l.length = x.length*b)
    (time : birth x ≤ 2+x.length*(2^k+1)) (ready : available k n b l x) :
    survives n (r*b) l x := by
  induction r generalizing x l with
  | zero =>
    obtain ⟨y,hy,eq,len,_,_⟩ := extend size hx (by omega) time ready
    rw [Nat.zero_mul, survives]
    exact ⟨y,hy,eq,by omega⟩
  | succ r ih =>
    obtain ⟨y,hy,eq,len,next,good⟩ := extend size hx (by omega) time ready
    have room := size.room
    rw [Nat.succ_mul]
    apply batch (by omega) l x y hy eq
    intro qs count
    apply ih hy (by omega) _ next
    · apply retain size _ (by omega) good qs count
      rw [spent]
      exact Nat.mul_le_mul_right b (by omega)
    · rw [List.length_append, count, spent, len, Nat.succ_mul, Nat.add_comm]

theorem adaptiveLower {k n b : Nat} (size : Size k n b) :
    survives n (k*b) [] [] := by
  have room := size.room
  have rows := size.rows
  refine play size k (x := []) (l := []) (by simp [legal]) (by simp) (by simp)
    (by simp [birth]) ?_
  refine ⟨range n, Subset.rfl, by simp; omega, ?_⟩
  intro i _
  simp [used,cost,cls,code]
  omega

theorem scales (k : Nat) (hk : 11 ≤ k) :
    Size k (2^(2*k)) (2^(2*k)/8) := by
  have step : 64*(2*k+3) < 2^k := by
    induction k, hk using Nat.le_induction with
    | base => decide
    | succ k hk ih => rw [Nat.pow_succ]; omega
  have square : 2^(2*k) = 2^k*2^k := by rw [two_mul, Nat.pow_add]
  have divisible : 8 ∣ 2^(2*k) := by
    refine ⟨2^(2*k-3), ?_⟩
    calc
      2^(2*k) = 2^(3+(2*k-3)) := by rw [show 3+(2*k-3) = 2*k by omega]
      _ = _ := by rw [Nat.pow_add]
  have row := (Nat.mul_div_cancel' divisible).symm
  have factor := Nat.mul_lt_mul_of_pos_right step (Nat.two_pow_pos k)
  rw [← square] at factor
  refine ⟨row, ?_, ?_, ?_⟩
  · have mono : 2^k ≤ 2^(2*k) := Nat.pow_le_pow_right (by decide) (by omega)
    omega
  · have strict : 8*((2*k+3)*2^k) < 2^(2*k)/8 := by
      rw [Nat.mul_assoc] at factor
      omega
    have result := Nat.mul_lt_mul_of_pos_left strict
      (show 0 < 2^(2*k)/8 by omega)
    calc
      _ = 8*(2^(2*k)/8)*((2*k+3)*2^k) := by rw [← row]
      _ = (2^(2*k)/8)*(8*((2*k+3)*2^k)) := by ring
      _ < _ := result
  · calc
      _ ≤ (k+1)*(2^k+2^k) := Nat.mul_le_mul_left _ (by omega)
      _ = (2*k+2)*2^k := by ring
      _ ≤ 2^k*2^k := Nat.mul_le_mul_right _ (by omega)
      _ = _ := square.symm

theorem sharp (k : Nat) (hk : 11 ≤ k) :
    survives (2^(2*k)) (k*(2^(2*k)/8)) [] [] :=
  adaptiveLower (scales k hk)

#print axioms sharp

end HiddenRows
