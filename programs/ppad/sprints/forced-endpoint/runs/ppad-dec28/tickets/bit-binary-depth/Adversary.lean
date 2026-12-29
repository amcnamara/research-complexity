import Cut

/-! Replace the window condition of HiddenRows by an earlier time in each
collision. The old row-counting results are used unmodified. -/
namespace BinaryDepth
open HiddenRows Finset

def ordered : Chain → Prop
  | [] => True
  | e::x => ordered x ∧ e.early ≤ birth x

def ok (n : ℕ) (x : Chain) : Prop := legal n x ∧ ordered x

def ready (k n b : ℕ) (l : Log) (x : Chain) (t : ℕ) : Prop :=
  birth x < t ∧ t ≤ n+2 ∧
  ∃ U : Times, U ⊆ range n ∧ b ≤ U.card ∧
    ∀ i ∈ U, i ∉ used x ∧ 2*k+3 < (cls n l i (parent n x)).card ∧
      ∃ d ∈ Icc 1 (birth x), sig l i d = sig l i t

theorem nextRows {k n b : ℕ} (sz : Size k n b) {l : Log} (budget : l.length ≤ k*b)
    {y : Chain} (short : y.length ≤ k+1)
    (good : ((light k n l).filter (fun i => (cls n l i (parent n y)).card ≤ 2*k+3)).card < b)
    (qs : Log) (len : qs.length = b) {t : ℕ} (later : birth y < t) (cap : t ≤ n+2)
    (many : (bad n l (birth y) t).card ≤ 2*b) :
    ready k n b (qs ++ l) y t := by
  let poor := (light k n l).filter fun i => (cls n l i (parent n y)).card ≤ 2*k+3
  let seen := (qs.map Q.row).toFinset
  let excluded := poor ∪ seen ∪ used y ∪ bad n l (birth y) t
  have seenBound : seen.card ≤ b := by
    refine List.toFinset_card_le _ |>.trans ?_
    simp [len]
  have small : excluded.card ≤ 5*b := by
    have h₁ := card_union_le poor seen
    have h₂ := card_union_le (poor ∪ seen) (used y)
    have h₃ := card_union_le (poor ∪ seen ∪ used y) (bad n l (birth y) t)
    have ht := usedBound y
    have hr := sz.room
    change poor.card < b at good
    unfold excluded
    omega
  refine ⟨later,cap,light k n l \ excluded, ?_, ?_, ?_⟩
  · intro i hi
    exact (mem_filter.mp (mem_sdiff.mp hi).1).1
  · have hr := sz.rows
    have num := manyLight (n := n) l budget
    have card := le_card_sdiff excluded (light k n l)
    omega
  · intro i hi
    obtain ⟨hl,hr⟩ := mem_sdiff.mp hi
    simp only [excluded,mem_union,not_or] at hr
    have before : 2*k+3 < (cls n l i (parent n y)).card :=
      Nat.lt_of_not_ge (fun h => hr.1.1.1 (mem_filter.mpr ⟨hl,h⟩))
    have unt : i ∉ qs.map Q.row := fun h => hr.1.1.2 (List.mem_toFinset.mpr h)
    have col := (unaffected l qs i unt).2
    refine ⟨hr.1.2,by simpa only [cls,col] using before,?_⟩
    have e : ¬ ∀ d ∈ Icc 1 (birth y), sig l i d ≠ sig l i t :=
      fun h => hr.2 (mem_filter.mpr ⟨(mem_filter.mp hl).1,h⟩)
    push_neg at e
    simpa only [sig,col] using e

theorem appendRow {k n b : ℕ} (sz : Size k n b) {x : Chain} {l : Log}
    (goodX : ok n x) (short : x.length ≤ k) {u : ℕ} (r : ready k n b l x u) :
    ∃ y, ok n y ∧ same n l x y ∧ y.length = x.length+1 ∧ birth y = u ∧
      ((light k n l).filter (fun i => (cls n l i (parent n y)).card ≤ 2*k+3)).card < b := by
  obtain ⟨late,cap,U,sub,many,info⟩ := r
  obtain ⟨i,hi,good⟩ := viable (l := l) sz U sub many
  obtain ⟨free,rich,d,hd,time⟩ := info i hi
  obtain ⟨dl,dp⟩ := mem_Icc.mp hd
  have excluded := card_insert_le i (used x)
  have totalUsed := usedBound x
  obtain ⟨a,ha⟩ := card_pos.mp (Nat.lt_of_lt_of_le (by omega)
    (le_card_sdiff (insert i (used x)) (cls n l i (parent n x))))
  obtain ⟨aCell,aFree⟩ := mem_sdiff.mp ha
  obtain ⟨aRow,aEq⟩ := mem_filter.mp aCell
  simp only [mem_insert,not_or] at aFree
  let e : Entry := ⟨i,a,d,u⟩
  have legalY : legal n (e::x) := ⟨goodX.1, mem_range.mp (sub hi), mem_range.mp aRow,
    Ne.symm aFree.1,free,aFree.2,dl,lt_of_le_of_lt dp late,late,cap⟩
  exact ⟨e::x,⟨legalY,goodX.2,dp⟩,appendSame free aEq time,rfl,rfl,good⟩

-- As in Adaptive.lean, with the stronger legality condition at *each* move.
def live (n : ℕ) : ℕ → Log → Chain → Prop
  | 0, l, x => ∃ y, ok n y ∧ same n l x y ∧ x.length % 2 ≠ y.length % 2
  | t+1, l, x => ∀ q, ∃ y, ok n y ∧ same n l x y ∧ live n t (q::l) y

theorem playBatch {n b r : ℕ} (pos : 0 < b) (l : Log) (x y : Chain)
    (hy : ok n y) (eq : same n l x y)
    (next : ∀ qs : Log, qs.length = b → live n r (qs ++ l) y) :
    live n (r+b) l x := by
  induction b generalizing l x with
  | zero => omega
  | succ b ih =>
    rw [← Nat.add_assoc,live]
    intro q
    refine ⟨y,hy,eq,?_⟩
    by_cases z : b = 0
    · subst b
      simpa using next [q] rfl
    · apply ih (by omega) (q::l) y (fun _ _ => rfl)
      intro qs len
      simpa [List.append_assoc] using next (qs ++ [q]) (by simp [len])

theorem play {k n b : ℕ} (sz : Size k n b) (r : ℕ)
    {l : Log} {x : Chain} (hx : ok n x) (rounds : x.length + r = k)
    (spent : l.length = x.length*b) {A : Times} (ne : A.Nonempty)
    (potential : (12*(r:ℝ)+1)*n ≤ score n l A)
    (elig : ∀ t ∈ A, ready k n b l x t) : live n (r*b) l x := by
  have pb : 0 < b := by have := sz.room; omega
  have pn : 0 < n := by have := sz.rows; omega
  induction r generalizing x l A with
  | _ =>
    obtain ⟨D,sub,nd,opt,better⟩ := maximize n l ne
    have big : 2 ≤ D.card := by
      by_cases large : 2 ≤ D.card
      · exact large
      have e : D.card = 1 := by have := card_pos.mpr nd; omega
      have bound := topScore n l nd
      rw [e,Nat.cast_one,Real.log_one,mul_zero] at bound
      have p : 0 < score n l A := lt_of_lt_of_le (by positivity) potential
      exact False.elim ((not_le_of_gt (p.trans_le better)) bound)
    have pos : ∀ t ∈ D, 1 ≤ t := fun t ht => Nat.le_trans (Nat.succ_pos _) (elig t (sub ht)).1
    obtain ⟨u,hu,G,gs,ng,lossG,future⟩ := cut sz.rows pb big pos opt
    obtain ⟨y,hy,eq,hylen,time,data⟩ := appendRow sz hx (by omega) (elig u (sub hu))
    first
    | rw [Nat.zero_mul,live]
      exact ⟨y,hy,eq,by omega⟩
    | rw [Nat.succ_mul]
      apply playBatch pb l x y hy eq
      intro qs count
      rename_i prev ih
      refine ih hy (by omega) ?_ ng ?_ ?_
      · rw [List.length_append,count,spent,hylen,Nat.succ_mul,Nat.add_comm]
      · have costG := batchScore n qs l ng
        rw [count] at costG
        have scaled : (n:ℝ) = 8*b := by exact_mod_cast sz.rows
        rw [Nat.cast_succ] at potential
        linarith
      · intro t ht
        obtain ⟨later,many⟩ := future t ht
        rw [← time] at later many
        have budget : l.length ≤ k*b := by
          rw [spent]
          exact Nat.mul_le_mul_right b (by omega)
        exact nextRows sz budget (by omega) data qs count later (elig t (sub (gs ht))).2.1 many

theorem beginGame {k n b : ℕ} (sz : Size k n b)
    (hn : 12*(k:ℝ)+1 ≤ Real.log n) : live n (k*b) [] [] := by
  have room := sz.room
  have rows := sz.rows
  let A := Ico 3 (n+3)
  have card : A.card = n := by simp [A]
  have ne : A.Nonempty := card_pos.mp (by omega)
  refine play sz k (by simp [ok,legal,ordered]) (by simp) (by simp) ne ?_ ?_
  · rw [startScore n ne,card,mul_comm]
    exact mul_le_mul_of_nonneg_left hn (Nat.cast_nonneg _)
  · intro t ht
    obtain ⟨lo,hi⟩ := mem_Ico.mp ht
    refine ⟨lo,by omega,range n,Subset.rfl,by simp; omega,?_⟩
    intro i _
    refine ⟨by simp [used],?_,1,by simp [birth],rfl⟩
    simp [cls,code]
    omega

def scale (k : ℕ) := 2^(32*(k+1))

theorem validScale (k : ℕ) : Size k (scale k) (scale k / 8) := by
  let m := 16*(k+1)
  have km : k ≤ m := by unfold m; omega
  have m11 : 11 ≤ m := by unfold m; omega
  have eq : 2^(2*m) = scale k := by
    unfold scale m
    rw [show 2*(16*(k+1)) = 32*(k+1) by omega]
  have s := scales m m11
  rw [eq] at s
  have room := s.room
  have growth : 2^k ≤ 2^m := Nat.pow_le_pow_right (by decide) km
  refine ⟨s.rows,by omega,lt_of_le_of_lt ?_ s.sparse,le_trans ?_ s.windows⟩
  · exact Nat.mul_le_mul_left _ (Nat.mul_le_mul (by omega) growth)
  · exact Nat.mul_le_mul (by omega) (by omega)

theorem logScale (k : ℕ) : 12*(k:ℝ)+1 ≤ Real.log (scale k) := by
  have le := Real.log_le_sub_one_of_pos (show 0 < (2:ℝ)⁻¹ by norm_num)
  rw [Real.log_inv] at le
  have half : (1:ℝ)/2 ≤ Real.log 2 := by linarith
  unfold scale
  rw [Nat.cast_pow,Real.log_pow,Nat.cast_mul,Nat.cast_succ]
  norm_num
  nlinarith [mul_le_mul_of_nonneg_left half (Nat.cast_nonneg (α := ℝ) k)]

theorem depth (k : ℕ) : live (scale k) (k*(scale k/8)) [] [] :=
  beginGame (validScale k) (logScale k)

#print axioms depth
end BinaryDepth
