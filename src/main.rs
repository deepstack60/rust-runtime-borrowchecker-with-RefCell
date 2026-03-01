use solana_sdk::{program_error::ProgramError, pubkey::Pubkey};
use std::cell::{RefMut, RefCell, Ref};
fn main(){

}
#[derive(Debug)]
pub struct Account{
   pub lamports: u64,
   pub data:Vec<u8>,
   pub owner: Pubkey,
   pub executable: bool,


}
#[derive(Debug)]
pub struct AccountInfo<'a>{
    pub key: & 'a Pubkey,
    pub lamports: RefCell<&'a mut u64>,
    pub data: RefCell<& 'a mut [u8]>,
    pub executable: bool,

}
impl<'a> AccountInfo<'a> {
    pub fn borrow_data(&self) -> Ref<'_, &'a mut [u8]> {
        self.data.borrow()
    }

    pub fn borrow_data_mut(&self) -> RefMut<'_, &'a mut [u8]> {
        self.data.borrow_mut()
    }

    pub fn try_borrow_data(&self)
        -> Result<Ref<'_, &'a mut [u8]>, ProgramError>
    {
        self.data
            .try_borrow()
            .map_err(|_| ProgramError::AccountBorrowFailed)
    }

    pub fn try_borrow_data_mut(&self)
        -> Result<RefMut<'_, &'a mut [u8]>, ProgramError>
    {
        self.data
            .try_borrow_mut()
            .map_err(|_| ProgramError::AccountBorrowFailed)
    }
}
