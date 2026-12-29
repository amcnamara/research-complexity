import Transcript

/-! Formal form of the lazy conversion in names.md at powers of two.
Spend exactly two old bit probes per augmented query by distributing the
activity check across the first h+1 queries of each row. -/
namespace BinaryDepth.Padding
open HiddenRows Finset
noncomputable section
open scoped Classical

def checkQ (n i j : ℕ) : Query :=
  ⟨true,⟨fun _ => n.testBit j,fun p => {off with x := p.testBit j},fun _ => blank⟩,(.y,i)⟩

def flag (n : ℕ) (x : Chain) (i j : ℕ) := observeBit n x (checkQ n i j)

def seen (n : ℕ) (x : Chain) (i h : ℕ) := ∃ j < h, flag n x i j = true

def active (i : ℕ) : Chain → Prop
  | [] => False
  | e::x => i = e.row ∨ active i x

theorem detected (h : ℕ) {n : ℕ} (scaleN : n = 2^h) {x : Chain} (valid : ok n x) (i : ℕ) :
    seen n x i (h+1) ↔ active i x := by
  induction x with
  | nil => simp [seen,active,flag,observeBit,checkQ,read,propMap,transfer,write,signals,reply]
  | cons e x ih =>
    have tail : ok n x := ⟨valid.1.1,valid.2.1⟩
    by_cases hit : i = e.row
    · rw [active,or_iff_left_of_imp (fun _ => hit)]
      refine iff_of_true ?_ hit
      have lo : e.spare < n := valid.1.2.2.1
      have free : e.spare ∉ used x := valid.1.2.2.2.2.2.1
      have pp : parent n x ≤ n ∧ parent n x ≠ e.spare := by
        cases x with
        | nil => simp [parent,lo.ne']
        | cons a y =>
          have lt : a.row < n := tail.1.2.1
          exact ⟨lt.le,fun eq => free (by simp [used,← show a.row = e.spare from eq])⟩
      by_contra no
      apply pp.2
      apply Nat.eq_of_testBit_eq
      intro j
      by_cases low : j < h+1
      · have f : flag n (e::x) i j ≠ true := fun e => no ⟨j,low,e⟩
        have bit (p : ℕ) : (if p = n then n.testBit j else p.testBit j) = p.testBit j := by
          split <;> simp_all only
        simp only [flag,observeBit,checkQ,read,propMap,transfer,write,signals,reply,
          probeAt,if_true,if_pos hit,dat,bit,Bool.and_true] at f
        cases a : (parent n x).testBit j <;> cases b : e.spare.testBit j <;> simp_all only [a,b,
          Bool.false_xor,Bool.true_xor,Bool.not_true,Bool.not_false,ne_eq,not_true_eq_false]
      · have gt : n < 2^j := by
          rw [scaleN]
          exact Nat.pow_lt_pow_right (by decide) (by omega)
        rw [Nat.testBit_lt_two_pow (lt_of_le_of_lt pp.1 gt),Nat.testBit_lt_two_pow (lo.trans gt)]
    · have eq (j : ℕ) : flag n (e::x) i j = flag n x i j := by
        simp only [flag,observeBit,checkQ,read,propMap,transfer,other hit]
      simpa only [active,hit,false_or,seen,eq] using ih tail

abbrev Mask := ℕ → Bool
abbrev Pair := ℕ × ℕ
def fitsPair (n : ℕ) (l : List Mask) (p : Pair) :=
  p.1 ≤ n ∧ p.2 ≤ n ∧ p.1 ≠ p.2 ∧ ∀ m ∈ l, m p.1 = m p.2

def bits : List Mask → ℕ → ℕ
  | [], _ => 0
  | m::l, i => 2 * bits l i + (m i).toNat

theorem boundBits (l : List Mask) (i : ℕ) : bits l i < 2^l.length := by
  induction l with
  | nil => simp [bits]
  | cons m l ih =>
    rw [bits,List.length_cons,Nat.pow_succ]
    cases m i <;> simp <;> omega

theorem matchBits (l : List Mask) {a b : ℕ} (eq : bits l a = bits l b) :
    ∀ m ∈ l, m a = m b := by
  induction l with
  | nil => simp
  | cons m l ih =>
    rw [bits,bits] at eq
    intro t ht
    rcases List.mem_cons.mp ht with rfl | u
    · cases h : t a <;> cases g : t b <;> simp [h,g] at eq ⊢ <;> omega
    · exact ih (by cases h : m a <;> cases g : m b <;> simp [h,g] at eq <;> omega) t u

theorem existsPair {n h : ℕ} (scaleN : n = 2^h) {l : List Mask} (short : l.length ≤ h) :
    ∃ p, fitsPair n l p := by
  have map : ∀ i ∈ range (n+1), bits l i ∈ range n := by
    intro i _
    rw [mem_range,scaleN]
    exact (boundBits l i).trans_le (Nat.pow_le_pow_right (by decide) short)
  obtain ⟨a,ha,b,hb,ab,eq⟩ := exists_ne_map_eq_of_card_lt_of_maps_to
    (by simp : (range n).card < (range (n+1)).card) map
  exact ⟨(a,b),Nat.le_of_lt_succ (mem_range.mp ha),Nat.le_of_lt_succ (mem_range.mp hb),
    ab,matchBits l eq⟩

def choose (n : ℕ) (l : List Mask) : Pair :=
  if h : ∃ p, fitsPair n l p then Classical.choose h else (0,0)

theorem chosen {n h : ℕ} (scaleN : n = 2^h) {l : List Mask} (short : l.length ≤ h) :
    fitsPair n l (choose n l) := by
  have ex := existsPair scaleN short
  rw [choose,dif_pos ex]
  exact Classical.choose_spec ex

-- The pool mask is the supplied padding on a Y or H query, zero elsewhere.
structure Extra where
  raw : Query
  pool : Mask

def row (q : Extra) := q.raw.addr.2

abbrev Names := ℕ → Pair
abbrev Mem := ℕ → List Mask × Bool

def diff (m : Mask) (p : Pair) := m p.1 ^^ m p.2

def answer (n : ℕ) (x : Chain) (p : Names) (q : Extra) : Bool :=
  observeBit n x q.raw ^^ (if active (row q) x then false else diff q.pool (p (row q)))

def supported (n h : ℕ) (s : Mem) (p : Names) :=
  ∀ i, fitsPair n (s i).1 (p i) ∧ (h ≤ (s i).1.length → p i = choose n (s i).1)

def consistent (n h : ℕ) (x : Chain) (s : Mem) :=
  ∀ i, (s i).1.length ≤ h ∧ ((s i).2 = true ↔ seen n x i (s i).1.length)

def update (h : ℕ) (s : Mem) (q : Extra) (b : Bool) : Mem :=
  fun i => if i = row q ∧ (s i).1.length < h then (q.pool :: (s i).1,(s i).2 || b) else s i

def test (n : ℕ) (s : Mem) (q : Extra) := checkQ n (row q) (s (row q)).1.length

def combine (n h : ℕ) (s : Mem) (q : Extra) (a b : Bool) :=
  let z := s (row q)
  a ^^ (if z.1.length < h ∨ (z.2 || b) = true then false else diff q.pool (choose n z.1))

theorem successor (n i r : ℕ) (x : Chain) :
    seen n x i (r+1) ↔ seen n x i r ∨ flag n x i r = true := by
  constructor
  · rintro ⟨j,lt,e⟩
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ lt) with lo|rfl
    · exact Or.inl ⟨j,lo,e⟩
    · exact Or.inr e
  · rintro (⟨j,lt,e⟩|e)
    · exact ⟨j,by omega,e⟩
    · exact ⟨r,by omega,e⟩

theorem updateOK {n h : ℕ} {s : Mem} {x : Chain} (c : consistent n h x s) (q : Extra) :
    consistent n h x (update h s q (observeBit n x (test n s q))) := by
  intro i
  unfold update
  split
  next a =>
    obtain ⟨rfl,lo⟩ := a
    simp only [List.length_cons,Bool.or_eq_true,successor,(c _).2]
    exact ⟨lo,Iff.rfl⟩
  next => exact c i

theorem revertNames {n h : ℕ} {s : Mem} {p : Names} {q : Extra} {b : Bool}
    (hp : supported n h (update h s q b) p) : supported n h s p := by
  intro i
  have k := hp i
  unfold update at k
  split at k
  next a =>
    obtain ⟨⟨u,v,ne,matchAll⟩,_⟩ := k
    exact ⟨⟨u,v,ne,fun m hm => matchAll m (List.mem_cons_of_mem _ hm)⟩,
      fun lo => False.elim (Nat.not_le.mpr a.2 lo)⟩
  next => exact k

theorem faithful {n h : ℕ} (scaleN : n = 2^h) {x : Chain} (valid : ok n x) {s : Mem}
    (c : consistent n h x s) (q : Extra) {p : Names}
    (hp : supported n h (update h s q (observeBit n x (test n s q))) p) :
    answer n x p q =
      combine n h s q (observeBit n x q.raw) (observeBit n x (test n s q)) := by
  unfold answer combine
  by_cases early : (s (row q)).1.length < h
  · have f := (hp (row q)).1
    simp only [update,eq_self_iff_true,early,and_self,if_true] at f
    have zero : diff q.pool (p (row q)) = false := by
      simp [diff,f.2.2.2 q.pool List.mem_cons_self]
    simp [zero,early]
  · have e := le_antisymm (c (row q)).1 (le_of_not_gt early)
    have tag : ((s (row q)).2 || observeBit n x (test n s q)) = true ↔ active (row q) x := by
      rw [Bool.or_eq_true,(c _).2,← detected h scaleN valid,successor]
      unfold test
      rw [e]
      rfl
    have pn := (revertNames hp (row q)).2 e.ge
    simp only [early,false_or,tag,pn]

inductive Plan : ℕ → Type where
  | stop {r : ℕ} (label : Bool) : Plan r
  | ask {r : ℕ} (q : Extra) (next : Bool → Plan r) : Plan (r+1)

def runPlan (n : ℕ) (x : Chain) (p : Names) :
    {r : ℕ} → Plan r → List (Extra × Bool) × Bool
  | _, .stop b => ([],b)
  | _, .ask q next =>
      let a := answer n x p q
      let rest := runPlan n x p (next a)
      ((q,a)::rest.1,rest.2)

def replay (n h : ℕ) : {r : ℕ} → Mem → Plan r → BinaryDepth.Tree (2*r)
  | _, _, .stop b => .stop b
  | _, s, .ask q next =>
      .ask q.raw fun a => .ask (test n s q) fun b =>
        replay n h (update h s q b) (next (combine n h s q a b))

theorem liftHistory {n h r : ℕ} (scaleN : n = 2^h) {x y : Chain}
    (vx : ok n x) (vy : ok n y) (p : Plan r) {s : Mem}
    (cx : consistent n h x s) (cy : consistent n h y s)
    (sameRun : history n x (replay n h s p) = history n y (replay n h s p)) :
    ∃ w, supported n h s w ∧ runPlan n x w p = runPlan n y w p := by
  induction p generalizing s with
  | stop label =>
    exact ⟨fun i => choose n (s i).1,fun i => ⟨chosen scaleN (cx i).1,fun _ => rfl⟩,rfl⟩
  | ask q next ih =>
    simp only [replay,history,Prod.mk.injEq,List.cons.injEq,eq_self_iff_true,true_and] at sameRun
    obtain ⟨⟨first,second,rest⟩,last⟩ := sameRun
    rw [first,second] at rest last
    have step := updateOK cx q
    rw [second] at step
    obtain ⟨w,hw,e⟩ := ih _ step (updateOK cy q) (Prod.ext rest last)
    have old := hw
    rw [← second] at old
    refine ⟨w,revertNames hw,?_⟩
    simp only [runPlan,faithful scaleN vx cx q old,faithful scaleN vy cy q hw,first,second,e]

theorem lifted (k r : ℕ) (len : 2*r = k*(scale k/8)) (p : Plan r) :
    let n := scale k
    ∃ x y v w a, ok n x ∧ ok n y ∧ promised n x v ∧ promised n y w ∧
      (∀ i, (a i).1 ≤ n ∧ (a i).2 ≤ n ∧ (a i).1 ≠ (a i).2) ∧
      firstBit n v ≠ firstBit n w ∧ runPlan n x a p = runPlan n y a p := by
  intro n
  let h := 32*(k+1)
  let s : Mem := fun _ => ([],false)
  have tr (j : ℕ) (e : j = k*(scale k/8)) (t : BinaryDepth.Tree j) :
      ∃ x y v w, ok n x ∧ ok n y ∧ promised n x v ∧ promised n y w ∧
        firstBit n v ≠ firstBit n w ∧ history n x t = history n y t := by
    subst j
    exact transcript k t
  obtain ⟨x,y,v,w,vx,vy,px,py,d,hr⟩ := tr _ len (replay n h s p)
  have initialOK (z : Chain) : consistent n h z s := by simp [consistent,s,seen]
  obtain ⟨a,ha,agree⟩ := liftHistory (n := n) (h := h) rfl vx vy p
    (initialOK x) (initialOK y) hr
  exact ⟨x,y,v,w,a,vx,vy,px,py,fun i =>
    ⟨(ha i).1.1,(ha i).1.2.1,(ha i).1.2.2.1⟩,d,agree⟩

theorem halfBudget (k : ℕ) : 2*(k*(scale k/16)) = k*(scale k/8) := by
  have eq : scale k = 16 * 2^(32*(k+1)-4) := by
    unfold scale
    conv => lhs; rw [show 32*(k+1) = 4+(32*(k+1)-4) by omega,Nat.pow_add]
  have e : scale k / 8 = 2*(scale k / 16) := by omega
  rw [e]
  ring

#print axioms detected
#print axioms halfBudget
#print axioms lifted
end
end BinaryDepth.Padding
